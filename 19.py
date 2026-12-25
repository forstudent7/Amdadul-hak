import sqlite3

con = sqlite3.connect("student.db")
cur = con.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS student(id, name)")

id = int(input("Enter ID: "))
name = input("Enter Name: ")

cur.execute("INSERT INTO student VALUES (?,?)", (id,name))
con.commit()

cur.execute("SELECT * FROM student")
print(cur.fetchall())

con.close()