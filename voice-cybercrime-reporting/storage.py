"""Local encrypted complaint storage. No identity fields are requested."""
import os, sqlite3, secrets
from contextlib import closing
from cryptography.fernet import Fernet

class Store:
    def __init__(self, path, key):
        self.path = path
        self.cipher = Fernet(key)
        with closing(sqlite3.connect(path)) as conn, conn:
            conn.execute('CREATE TABLE IF NOT EXISTS complaints (id TEXT PRIMARY KEY, payload BLOB NOT NULL, category TEXT NOT NULL, status TEXT NOT NULL)')

    def submit(self, text, category):
        if not text.strip():
            raise ValueError('Complaint cannot be empty')
        report_id = secrets.token_urlsafe(24)
        payload = self.cipher.encrypt(text.encode('utf-8'))
        with closing(sqlite3.connect(self.path)) as conn, conn:
            conn.execute('INSERT INTO complaints VALUES (?, ?, ?, ?)', (report_id, payload, category, 'received'))
        return report_id

    def status(self, report_id):
        with closing(sqlite3.connect(self.path)) as conn:
            row = conn.execute('SELECT status FROM complaints WHERE id = ?', (report_id,)).fetchone()
        return row[0] if row else None

    def read_local(self, report_id):
        with closing(sqlite3.connect(self.path)) as conn:
            row = conn.execute('SELECT payload FROM complaints WHERE id = ?', (report_id,)).fetchone()
        return self.cipher.decrypt(row[0]).decode('utf-8') if row else None

def open_store():
    return Store(os.environ.get('REPORT_DB', 'complaints.db'), os.environ['REPORT_KEY'].encode())
