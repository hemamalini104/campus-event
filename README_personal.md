# Campus Event Reporting — Personal README
# Overview

The project describes about event management system that involves both the admin as well as the user/ student.
The student and the admin are provided with different access facilities based on their credentials.
Use different tables to distinguish the student and the college.

# Implementation
Created 5 tables in campus_db
College, student, attendance, event and feedback for the respective operations


# How to run
1. Create virtual env:
   - python -m venv .venv
   - Activate: .venv\\Scripts\\activate (Windows) or source .venv/bin/activate (macOS/Linux)
2. Install:
   - pip install -r requirements.txt
3. Init DB:
   - python -c "from db import init_db; init_db()"
4. Seed sample data:
   - python sample_data.py
5. Run:
   - python app.py