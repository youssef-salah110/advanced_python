import sqlite3

conn = sqlite3.connect("students.db")
cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT, grade REAL)")

try:
    conn.execute("BEGIN")        
    cur.execute("INSERT INTO students VALUES (1, 'Ali', 85.5)")
    cur.execute("INSERT INTO students VALUES (2, 'Sara', 92.0)")

    5 / 0                        
    conn.commit()              
except:
    print("Error happened. Rolling back.")
    conn.rollback()

for row in cur.execute("SELECT * FROM students"):
    print(row)

conn.close()
