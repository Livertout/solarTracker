import sqlite3
import time

class BaseDeDonnees:
    def __init__(self, path="/sd/data.db"):
        self.path = path

    def init_db(self):
        conn = sqlite3.connect(self.path)
        cur = conn.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS variables (nom TEXT PRIMARY KEY, valeur TEXT)")
        cur.execute("CREATE TABLE IF NOT EXISTS logs (timestamp TEXT, action TEXT)")
        conn.commit()
        conn.close()

    def log(self, action, details=""):
        conn = sqlite3.connect(self.path)
        cur = conn.cursor()
        timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
        cur.execute("INSERT INTO logs VALUES (?, ?)", (timestamp, f"{action} | {details}"))
        conn.commit()
        conn.close()

    def get_variable(self, nom):
        conn = sqlite3.connect(self.path)
        cur = conn.cursor()
        cur.execute("SELECT valeur FROM variables WHERE nom = ?", (nom,))
        result = cur.fetchone()
        conn.close()
        return result[0] if result else None

    def _connect(self):
        return sqlite3.connect(self.path)