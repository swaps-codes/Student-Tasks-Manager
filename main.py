import sqlite3
#connect to database
connection=sqlite3.connect("student_tasks.db")
cursor=connection.cursor()
#create table if it doesnt exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks(
id INTEGER PRIMARY KEY AUTOINCREMENT,
task TEXT,
due_date TEXT,
status TEXT)""")
connection.commit()
#Tasklist
tasks=[]
completed_tasks=[]
#load saved tasks from database
cursor.execute("SELECT task,due_date,status FROM tasks")
saved_tasks=cursor.fetchall()
for task_name,due_date,status in saved_tasks:
    task_details=task_name+"|Due:"+due_date
    if status=="pending":
        tasks.append(task_details)
    elif status=="completed":
        completed_tasks.append(task_details)
#welcome message
print("Welcome to Student Task Manager!")
print("lets's organise your studies.")
#continuous menu
while True:
#main menu
 print("\n===============================")
 print("STUDENT TASK MANAGER")
 print("================================")
 print("1.Add Task")
 print("2.View Tasks")
 print("3.Delete Task")
 print("4.Mark Task as Completed")
 print("5.View Completed Tasks")
 print("6.Exit")
#taking user's choice
 choice=input("Enter your choice:")
 if choice=="1":
     task=input("Enter Your task:")
     due_date=input("Enter due date(DD-MM-YYYY:)")
     tasks.append(task+"|Due:"+due_date)
     cursor.execute(
         "INSERT INTO tasks(task,due_date,status)VALUES(?,?,?)",
                (task,due_date,"pending")
     )
     connection.commit()
     print("Task added successfully!")
 elif choice=="2":
     cursor.execute(
         "SELECT id,task,due_date,status FROM tasks WHERE status=?",
         ("pending",)
     )
     saved_tasks=cursor.fetchall()
     print("\nYour Pending Tasks:")
     if len(saved_tasks)==0:
         print("No pending tasks!")
     else:
         for i,task in enumerate(saved_tasks,start=1):
             print(i,".",task[1],"|Due:",task[2])
 elif choice=="3":
     cursor.execute(
         "SELECT id,task,due_date FROM tasks WHERE status=?",
         ("pending",)
     )
     saved_tasks=cursor.fetchall()
     print("\nYour Tasks:")
     if len(tasks)==0:
         print("No tasks available.")
     else:
        for i,task in enumerate(saved_tasks, start=1):
            print(i,".",task[1],"|Due:",task[2])
            try:
                task_number=int(input("Enter task number to delete:"))
                if 1<=task_number<=len(saved_tasks):
                    task_id=saved_tasks[task_number-1][0]
                    cursor.execute(
                        "DELETE FROM tasks WHERE id=?",
                        (task_id,)
                    )
                    connection.commit()
                    print("Task deleted successfully!")
                else:
                    print("Invalid task number!")
            except ValueError:
                print("please enter a valid number!")
                continue
 elif choice=="4":
     print("\nYour Tasks:")
     if len(tasks)==0:
         print("No pending tasks!")
     else:
         for i,task in enumerate(tasks,start=1):
             print(i,".",task)
             try:
                 task_number=int(input("Enter task number to complete:"))
             except ValueError:
                 print("Please enter a valid number!")
                 continue
             if 1<=task_number<=len(tasks):
                 completed_task=tasks.pop(task_number-1)
                 completed_tasks.append(completed_task)
                 print(completed_task,"marked as completed!")
             else:
                 print("Invalid task number!")
 elif choice=="5":
     print("\nCompleted Tasks:")
     if len(completed_tasks)==0:
         print("No completed tasks yet!")
     else:
         for i,task in enumerate(completed_tasks,start=1):
             print(i,".",task)
 elif choice=="6":
     print("Thankyou for using Student Task Manager!")
     break
 else:
     print("Invalid choice! Please enter a number between 1 and 6.")