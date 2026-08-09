'''
simple SQLite -backed storage for per- user query history
'''


from anthropic.types import citation_char_location_param
from anthropic.types import citation_char_location_param
from anthropic.types import citation_char_location_param
from anthropic.types import citation_char_location_param
from anthropic.types import citation_char_location_param
import sqlite3
import sqlite3
import threading
from datetime import datetime, timezone
from pathlib import Path

DB_path = Path(__file__).resolve().parent /'history.db'

_local = threading.local()


def get_connection() -> sqlite3.Connection:
    '''return a connection private to the current thread.'''
    conn = getattr(_local, 'conn', None)
    if conn is None:
        conn = sqlite3.connect(DB_path, check_same_thread= False)
        conn.execute('PRAGMA Journal_mode= WAL;')
        _local.conn = conn

    return conn


def init_db() -> None:
    ''' create the history table if it doesn't exist yet. Call once at startup.'''
    conn = get_connection()
    conn.execute(
        '''
        CREATE TABLE IF NOT EXISTS query_history(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            created_at TEXT NOT NULL,
            patient_text TEXT,
            doctor_text TEXT,
            audio_url TEXT,
            had_image INTEGER NOT NULL DEFAULT 0,
            had_video INTEGER NOT NULL DEFAULT 0
        )
        '''
    ) 
    conn.execute(
        'CREATE INDEX IF NOT EXISTS idx_query_history_username ON query_history(username)'
    )    
    conn.commit()

def save_query(
    username: str,
    patient_text: str,
    doctor_text: str,
    audio_url: str,
    had_image: bool= False,
    had_video: bool = False,
) -> int:
    "Insert one consultation record and return its new row id."
    conn = get_connection()
    cur = conn.execute(
        """
        INSERT INTO query_history
        (username, created_at, patient_text, doctor_text, audio_url, had_image, had_video)
        VALUES (?,?,?,?,?,?,?)
        """,
        (
                username.strip(),
                datetime.now(timezone.utc).isoformat(),
                patient_text,
                doctor_text,
                audio_url,
                int(bool(had_image)),
                int(bool(had_video)),
       ),
    )
    conn.commit()
    return cur.lastrowid

def get_history(username: str, limit: int = 50)-> list[dict]:
    """Return the most recent consultations for a username, newest first."""   
    conn = get_connection()
    cur = conn.execute(
        """
            SELECT id, username, created_at, patient_text, doctor_text, audio_url, had_image, had_video
            FROM query_history
            WHERE username=?
            ORDER BY  id DESC
            LIMIT ?
        """,
        (username.strip(), limit),
    )
    rows = cur.fetchall()
    return[
        {
            'id':  r[0],
            'username': r[1],
            'created_at': r[2],
            'patient_text': r[3],
            'doctor_text': r[4],
            'audio_url': r[5],
            'had_image': bool(r[6]),
            'had_video': bool(r[7]),
        }
        for r in rows
    ]