import sqlite3
#connect to database
connection=sqlite3.connect("student_tasks.db")
cursor=connection.cursor()
cursor.execute("SELECT*FROM tasks")
results=cursor.fetchall()
print("Update Tasks:")
for task in results:
    print(task)
#closeconnection
connection.close()