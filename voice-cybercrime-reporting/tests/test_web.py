from cryptography.fernet import Fernet

from storage import Store
from web_app import create_app


def test_submit_route(tmp_path):
    store = Store(tmp_path / "web.db", Fernet.generate_key())
    client = create_app(store=store).test_client()
    response = client.post(
        "/submit", data={"complaint": "fake bank email asked for password"}
    )
    assert response.status_code == 200
    assert b"Report stored" in response.data


def test_empty_submit_redirects(tmp_path):
    store = Store(tmp_path / "web.db", Fernet.generate_key())
    client = create_app(store=store).test_client()
    response = client.post("/submit", data={"complaint": " "})
    assert response.status_code == 302
