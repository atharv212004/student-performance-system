import sqlite3

conn = sqlite3.connect('..\..\instance\student_performance.db')
cur = conn.cursor()
print('tables:', [row[0] for row in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()])
for name in ['student_record','studentrecord','user','users','prediction_log','predictionlog']:
    try:
        cols = [r[1] for r in cur.execute(f"PRAGMA table_info({name})").fetchall()]
        if cols:
            print('\nTable', name, 'cols', cols)
            print('count', cur.execute(f"SELECT COUNT(*) FROM {name}").fetchone()[0])
            if name.lower().startswith('student'):
                print('sample', cur.execute(f"SELECT gender,class_participation,extracurricular_activity,final_exam_marks,result FROM {name} LIMIT 5").fetchall())
    except Exception as e:
        print('skip', name, e)
conn.close()
