import sqlite3

con = sqlite3.connect("student.db")
cur = con.cursor()

cur.execute("UPDATE student SET name=? WHERE id=?", ("Karim",1))
con.commit()

cur.execute("SELECT * FROM student")
print(cur.fetchall())

con.close()