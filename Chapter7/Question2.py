import sqlite3

con=sqlite3.connect('school.db')
curs=con.cursor()

name=input("enter name:")
grade = float(input("Enter grade: "))

curs.execute("INSERT INTO student(name, grade) VALUES (?, ?)", (name, grade))

MYDATA=curs.execute("SELECT * FROM student")

rows = curs.fetchall()

for row in rows:
    print(row)

con.commit()
con. Close
