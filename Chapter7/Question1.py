import sqlite3

con=sqlite3.connect('school.db')
curs=con.cursor()

curs.execute("create table student(ID INTEGER PRIMARY KEY,NAME TEXT,GRADE REAL)")

curs.execute("INSERT INTO student VALUES(20,'MOHAMMED',3)")
curs.execute("INSERT INTO student VALUES(50,'YOUSSEF',3)")
curs.execute("INSERT INTO student VALUES(30,'MARIAM',3)")

MYDATA=curs.execute("SELECT * FROM student")

for row in MYDATA:
    print(row)

con.commit()
con.close
