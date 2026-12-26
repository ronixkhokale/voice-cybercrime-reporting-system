from cryptography.fernet import Fernet
from classifier import train, classify
from storage import Store
import sqlite3
import pytest

def test_storage(tmp_path):
    path = tmp_path / 'test.db'
    store = Store(path, Fernet.generate_key())
    text = 'Synthetic private complaint'
    rid = store.submit(text, 'needs_review')
    assert store.status(rid) == 'received'
    assert store.status('unknown') is None
    assert store.read_local(rid) == text
    with sqlite3.connect(path) as conn:
        assert text.encode() not in conn.execute('SELECT payload FROM complaints').fetchone()[0]
    with pytest.raises(ValueError):
        store.submit(' ', 'needs_review')

def test_classifier():
    model = train()
    category, score = classify('fake bank email asked for password', model, threshold=0)
    assert category == 'phishing'
    assert 0 <= score <= 1
    assert classify('unrelated words', model, threshold=1)[0] == 'needs_review'
