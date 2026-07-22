# Create a database file school.db
#
# create a table Student with fields roll_no(pk),name,age,gender,course,mark
#
# write a menu driven code
#
#                     1.Insert Student details
#                     2.Read all student details
#                     3.search a student by rollno
#                     4.update the mark of a student
#                     5.Delete a student record
#                     6.Exit

import mysql.connector

con=mysql.connector.connect(user="root",password="Jazal@123",host="localhost",database="school")
cur = con.cursor()
#if not exists  cur.execute('''create table student(roll_no int primary key,name varchar(30),age int,gender varchar(20),course varchar(20),mark int)''')
# print('created table')


def insert_record():
    r = int(input('Enter your roll_no:'))
    n = input('Enter your name:')
    a = int(input('Enter your age:'))
    g = input('Enter your gender:')
    c = input('Enter your course:')
    m = int(input('Enter your marks:'))
    cur.execute('insert into student(roll_no,name,age,gender,course,mark) values(%s,%s,%s,%s,%s,%s)',(r, n, a, g, c, m))
    con.commit()
    print('Student data inserted')


def read_record():
    cur.execute("select * from student")
    data = cur.fetchall()
    if data:
        print(data)
        for i in data:
            print(i)
    else:
        print("No such record found")


def search_record():
    r = int(input("Enter roll number to search:"))
    cur.execute("select * from student where roll_no=%s", (r,))
    data = cur.fetchall() #or use fetchone sunce one record is only fetch
    if data:
        print(data)
    else:
        print("No such record found")

def update_record():
    r = int(input("Enter roll number:"))
    m = int(input("Enter new mark:"))
    cur.execute("select * from student where roll_no=%s", (r,))
    data = cur.fetchall()
    if data:
        cur.execute("update student set mark=%s where roll_no=%s", (m, r))
        con.commit()
    else:
        print("No such data found to update")

def delete_record():
    r = int(input("Enter roll number to delete:"))
    cur.execute("select * from student where roll_no=%s", (r,))
    data = cur.fetchall()
    if data:
        cur.execute("delete from student where roll_no=%s", (r,))
        con.commit()
    else:
        print("No such record found")

while True:
    print("\n1.Insert")
    print("2.Read")
    print("3.Search")
    print("4.Update")
    print("5.Delete")
    print("6.Exit")

    ch = int(input("Enter your choice: "))
    if ch == 1:
        insert_record()
    elif ch == 2:
        read_record()
    elif ch == 3:
        search_record()
    elif ch == 4:
        update_record()
    elif ch == 5:
        delete_record()
    elif ch == 6:
        print("Exited")
        break
    else:
        print("Invalid choice")