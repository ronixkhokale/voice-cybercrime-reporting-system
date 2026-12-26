"""Small local Flask interface for the cybercrime-reporting prototype.

This is intentionally a local research demo. It does not submit reports to
authorities and should only be used with synthetic or approved test data.
"""
import os
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, url_for

from classifier import classify, train
from storage import open_store


def create_app(store=None, model=None):
    app = Flask(__name__, template_folder="templates")
    app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET", "local-demo-key")
    app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024
    store = store or open_store()
    model = model or train()

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.post("/submit")
    def submit():
        text = request.form.get("complaint", "").strip()
        if not text:
            flash("Enter a complaint before submitting.", "error")
            return redirect(url_for("index"))
        category, score = classify(text, model)
        report_id = store.submit(text, category)
        return render_template(
            "result.html", report_id=report_id, category=category, score=score
        )

    @app.post("/transcribe")
    def transcribe_audio():
        uploaded = request.files.get("audio")
        if not uploaded or not uploaded.filename:
            flash("Choose an audio file first.", "error")
            return redirect(url_for("index"))
        upload_dir = Path(app.instance_path) / "uploads"
        upload_dir.mkdir(parents=True, exist_ok=True)
        audio_path = upload_dir / Path(uploaded.filename).name
        uploaded.save(audio_path)
        try:
            from speech_to_text import transcribe

            text = transcribe(audio_path)
        except ImportError:
            flash("Install the optional Whisper dependencies before using audio.", "error")
            return redirect(url_for("index"))
        except Exception as exc:  # surface a useful local error without crashing Flask
            flash(f"Audio transcription failed: {exc}", "error")
            return redirect(url_for("index"))
        return render_template("transcript.html", transcript=text)

    @app.get("/status/<report_id>")
    def status(report_id):
        return render_template("status.html", report_id=report_id, status=store.status(report_id))

    return app


if __name__ == "__main__":
    create_app().run(debug=False, host="127.0.0.1", port=5000)
