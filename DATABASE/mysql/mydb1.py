import mysql.connector
#TO CREATE CONNECTION
# con=mysql.connector.connect(user="root",password="Jazal@123",host="localhost")
# print("Success")
#
# c=con.cursor()
# c.execute("create database companydb")
# print("created db")

con=mysql.connector.connect(user="root",password="Jazal@123",host="localhost",database="companydb")
c=con.cursor()


# c.execute("create table employee(empid int primary key NOT NULL,name varchar(20),age int,salary int,designation varchar(20),place varchar(20))")
# c.execute(''' insert into employee (empid, name, age, salary, designation, place) values (101, "Arun", 23, 30000, "Developer", "ekm"),
# (102, "Amal", 24, 40000, "Sales", "tvm"),
# (103, "Anu", 30, 50000, "Developer",  "ekm")''')
# con.commit()

# s
c.execute("select * from employee")
k=c.fetchall()
print(k)