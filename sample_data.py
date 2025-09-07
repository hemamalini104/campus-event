from db import init_db, insert

if __name__ == '__main__':
    init_db()
    cid = insert('College', {'name':'ABC Institute'})
    s1 = insert('Student', {'name':'Alice', 'email':'alice@example.com', 'college_id': cid})
    s2 = insert('Student', {'name':'Bob', 'email':'bob@example.com', 'college_id': cid})
    e1 = insert('Event', {'college_id': cid, 'title':'Hackathon', 'type':'Hackathon', 'date':'2025-09-20'})
    e2 = insert('Event', {'college_id': cid, 'title':'ML Workshop', 'type':'Workshop', 'date':'2025-09-15'})
    print('seeded', cid, s1, s2, e1, e2)
