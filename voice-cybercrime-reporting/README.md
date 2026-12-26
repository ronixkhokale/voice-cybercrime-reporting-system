# AI-Driven Voice-Based Cybercrime Reporting System

A reconstructed educational prototype based on the final-year project implementation notes (Chapter 4, pp. 18–24). This repository is a new reconstruction, not the recovered original source code. It is not a real reporting service and does not transmit complaints to authorities. Use synthetic data only.

## Architecture

Text or optional local Whisper audio transcription → TF-IDF/logistic regression baseline → suggested category or human review → authenticated encryption → SQLite → random tracking ID. A local Flask dashboard is now included for text submission, audio transcription approval, and tracking-status lookup.

The report describes a broader architecture (React/Node, Whisper, BERT/LSTM voting, MongoDB and investigator dashboard), while its conceptual snippets show Google speech recognition, RC4, TF-IDF/logistic regression and SQLite. This version implements the simpler baseline, substitutes local Whisper for external speech recognition, and replaces obsolete RC4 with Fernet authenticated encryption. BERT/LSTM voting, MongoDB, web UI, investigator authentication and WER/CER evaluation are not implemented. No accuracy or anonymity guarantee is claimed. Text may contain identifying information; category and status remain plaintext, and the tracking ID must be kept private. The key must be stored securely outside the repository. This is a local single-user prototype, not a production security design.

## Windows PowerShell setup

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:REPORT_KEY = & .\.venv\Scripts\python.exe -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"
.\.venv\Scripts\python.exe app.py submit
.\.venv\Scripts\python.exe app.py status YOUR_TRACKING_ID
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe web_app.py
```

Open `http://127.0.0.1:5000` after starting `web_app.py`. The dashboard is for local demonstration only. It does not contact law enforcement or provide an investigator portal.

Keep the same key securely for later sessions; generating a new key does not decrypt old records. Do not commit keys, databases, recordings or real complaint text.

## Optional voice input

Install FFmpeg separately and ensure it is on PATH. Install optional dependencies with `python -m pip install -r requirements-voice.txt` using the virtual environment Python. Run `python app.py submit --audio sample.wav` with a synthetic recording. Whisper translates supported speech into English locally after its model weights are downloaded. The transcript is displayed for approval before storage. Voice inference has not been tested in the reconstruction environment.

## Evaluation

The included tests exercise encrypted storage, tracking, empty input, basic classifier behavior, and the Flask submission route. The 16 synthetic training examples are not a benchmark. No held-out performance results are reported. Future work: collect a properly licensed and labeled dataset, evaluate held-out classification and transcription, train BERT and LSTM, compare voting to the baseline, and add authenticated role-based investigator access.
