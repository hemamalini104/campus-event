import sqlite3
from pathlib import Path

DB_PATH = Path('campus_db.db')
SCHEMA_FILE = Path('models.sql')

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON;')
    return conn

def init_db():
    if not SCHEMA_FILE.exists():
        raise FileNotFoundError('models.sql not found')
    sql = SCHEMA_FILE.read_text()
    with get_conn() as conn:
        conn.executescript(sql)
    print('DB initialized at', DB_PATH)

def insert(table, data: dict):
    keys = ','.join(data.keys())
    qmarks = ','.join(['?']*len(data))
    vals = tuple(data.values())
    q = f"INSERT INTO {table} ({keys}) VALUES ({qmarks})"
    with get_conn() as conn:
        cur = conn.execute(q, vals)
        conn.commit()
        return cur.lastrowid

def fetch_all(q, params=()):
    with get_conn() as conn:
        cur = conn.execute(q, params)
        rows = [dict(r) for r in cur.fetchall()]
    return rows

def fetch_one(q, params=()):
    with get_conn() as conn:
        cur = conn.execute(q, params)
        row = cur.fetchone()
    return dict(row) if row else None

# Reports
def report_event_popularity():
    q = '''
    SELECT e.event_id, e.title, e.type, c.name as college, COUNT(r.reg_id) AS total_reg
    FROM Event e
    LEFT JOIN Registration r ON e.event_id = r.event_id
    LEFT JOIN College c ON e.college_id = c.college_id
    GROUP BY e.event_id
    ORDER BY total_reg DESC;
    '''
    return fetch_all(q)

def report_student_participation():
    q = '''
    SELECT s.student_id, s.name, c.name as college, COUNT(a.att_id) as events_attended
    FROM Student s
    LEFT JOIN Attendance a ON s.student_id = a.student_id
    LEFT JOIN College c ON s.college_id = c.college_id
    GROUP BY s.student_id
    ORDER BY events_attended DESC;
    '''
    return fetch_all(q)

def report_top_students(limit=3):
    q = '''
    SELECT s.student_id, s.name, c.name as college, COUNT(a.att_id) as events_attended
    FROM Student s
    JOIN Attendance a ON s.student_id = a.student_id
    LEFT JOIN College c ON s.college_id = c.college_id
    GROUP BY s.student_id
    ORDER BY events_attended DESC
    LIMIT ?;
    '''
    return fetch_all(q, (limit,))

def report_feedback_avg():
    q = '''
    SELECT e.event_id, e.title, AVG(f.rating) as avg_rating, COUNT(f.feed_id) as num_feedback
    FROM Event e
    LEFT JOIN Feedback f ON e.event_id = f.event_id
    GROUP BY e.event_id
    ORDER BY avg_rating DESC;
    '''
    return fetch_all(q)
