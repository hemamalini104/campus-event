PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS College (
  college_id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS Student (
  student_id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  email TEXT UNIQUE,
  college_id INTEGER NOT NULL,
  FOREIGN KEY(college_id) REFERENCES College(college_id)
);

CREATE TABLE IF NOT EXISTS Event (
  event_id INTEGER PRIMARY KEY AUTOINCREMENT,
  college_id INTEGER NOT NULL,
  title TEXT NOT NULL,
  type TEXT,
  date TEXT,
  capacity INTEGER DEFAULT 0,
  FOREIGN KEY(college_id) REFERENCES College(college_id)
);

CREATE TABLE IF NOT EXISTS Registration (
  reg_id INTEGER PRIMARY KEY AUTOINCREMENT,
  student_id INTEGER NOT NULL,
  event_id INTEGER NOT NULL,
  registered_at TEXT DEFAULT (datetime('now')),
  UNIQUE(student_id, event_id),
  FOREIGN KEY(student_id) REFERENCES Student(student_id),
  FOREIGN KEY(event_id) REFERENCES Event(event_id)
);

CREATE TABLE IF NOT EXISTS Attendance (
  att_id INTEGER PRIMARY KEY AUTOINCREMENT,
  student_id INTEGER NOT NULL,
  event_id INTEGER NOT NULL,
  ts TEXT DEFAULT (datetime('now')),
  UNIQUE(student_id, event_id),
  FOREIGN KEY(student_id) REFERENCES Student(student_id),
  FOREIGN KEY(event_id) REFERENCES Event(event_id)
);

CREATE TABLE IF NOT EXISTS Feedback (
  feed_id INTEGER PRIMARY KEY AUTOINCREMENT,
  student_id INTEGER NOT NULL,
  event_id INTEGER NOT NULL,
  rating INTEGER CHECK(rating BETWEEN 1 AND 5),
  comment TEXT,
  submitted_at TEXT DEFAULT (datetime('now')),
  UNIQUE(student_id, event_id),
  FOREIGN KEY(student_id) REFERENCES Student(student_id),
  FOREIGN KEY(event_id) REFERENCES Event(event_id)
);
