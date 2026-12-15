import sqlite3, json
from pathlib import Path
DB = Path(__file__).resolve().parent / "grainscan.db"

def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS analyses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            grain TEXT NOT NULL,
            scan_type TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            result_json TEXT NOT NULL
        )""")

def save_analysis(grain, scan_type, result):
    with connect() as con:
        cur = con.execute(
            "INSERT INTO analyses(grain, scan_type, result_json) VALUES(?,?,?)",
            (grain, scan_type, json.dumps(result))
        )
        return cur.lastrowid

def list_history():
    with connect() as con:
        rows = con.execute("SELECT id, grain, scan_type, created_at FROM analyses ORDER BY id DESC LIMIT 100").fetchall()
        return [dict(r) for r in rows]

def get_analysis(record_id):
    with connect() as con:
        row = con.execute("SELECT * FROM analyses WHERE id=?", (record_id,)).fetchone()
        if not row: return None
        d = dict(row)
        d["result"] = json.loads(d.pop("result_json"))
        return d
