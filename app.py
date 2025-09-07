from flask import Flask, request, jsonify
from db import init_db, insert, fetch_one, fetch_all, report_event_popularity, report_student_participation, report_top_students, report_feedback_avg
import sqlite3

app = Flask(__name__)

@app.route('/init', methods=['POST'])
def init_route():
    init_db()
    return jsonify({'message':'db initialized'})

@app.route('/college', methods=['POST'])
def create_college():
    data = request.json
    name = data.get('name')
    if not name:
        return jsonify({'error':'name required'}), 400
    try:
        cid = insert('College', {'name': name})
        return jsonify({'college_id': cid})
    except sqlite3.IntegrityError as e:
        return jsonify({'error': str(e)}), 400

@app.route('/student', methods=['POST'])
def create_student():
    data = request.json
    name = data.get('name')
    college_id = data.get('college_id')
    email = data.get('email')
    if not all([name, college_id]):
        return jsonify({'error':'name and college_id required'}), 400
    try:
        sid = insert('Student', {'name': name, 'college_id': college_id, 'email': email})
        return jsonify({'student_id': sid})
    except sqlite3.IntegrityError as e:
        return jsonify({'error': str(e)}), 400

@app.route('/event', methods=['POST'])
def create_event():
    data = request.json
    title = data.get('title')
    college_id = data.get('college_id')
    type_ = data.get('type')
    date = data.get('date')
    if not all([title, college_id]):
        return jsonify({'error':'title and college_id required'}), 400
    eid = insert('Event', {'title': title, 'college_id': college_id, 'type': type_, 'date': date})
    return jsonify({'event_id': eid})

@app.route('/register', methods=['POST'])
def register_for_event():
    data = request.json
    student_id = data.get('student_id')
    event_id = data.get('event_id')
    if not all([student_id, event_id]):
        return jsonify({'error':'student_id and event_id required'}), 400
    try:
        rid = insert('Registration', {'student_id': student_id, 'event_id': event_id})
        return jsonify({'reg_id': rid})
    except sqlite3.IntegrityError as e:
        return jsonify({'error': str(e)}), 400

@app.route('/attendance', methods=['POST'])
def mark_attendance():
    data = request.json
    student_id = data.get('student_id')
    event_id = data.get('event_id')
    if not all([student_id, event_id]):
        return jsonify({'error':'student_id and event_id required'}), 400
    try:
        aid = insert('Attendance', {'student_id': student_id, 'event_id': event_id})
        return jsonify({'att_id': aid})
    except sqlite3.IntegrityError as e:
        return jsonify({'error': str(e)}), 400

@app.route('/feedback', methods=['POST'])
def submit_feedback():
    data = request.json
    student_id = data.get('student_id')
    event_id = data.get('event_id')
    rating = data.get('rating')
    comment = data.get('comment')
    if not all([student_id, event_id, rating]):
        return jsonify({'error':'student_id, event_id and rating required'}), 400
    try:
        fid = insert('Feedback', {'student_id': student_id, 'event_id': event_id, 'rating': rating, 'comment': comment})
        return jsonify({'feed_id': fid})
    except sqlite3.IntegrityError as e:
        return jsonify({'error': str(e)}), 400

# Reports
@app.route('/report/event_popularity', methods=['GET'])
def api_event_popularity():
    return jsonify(report_event_popularity())

@app.route('/report/student_participation', methods=['GET'])
def api_student_participation():
    return jsonify(report_student_participation())

@app.route('/report/top_students', methods=['GET'])
def api_top_students():
    n = int(request.args.get('n', 3))
    return jsonify(report_top_students(n))

@app.route('/report/feedback_avg', methods=['GET'])
def api_feedback_avg():
    return jsonify(report_feedback_avg())

if __name__ == '__main__':
    app.run(debug=True)
