import mysql.connector
con=mysql.connector.connect(user="root",password="Jazal@123",host="localhost",database="companydb2")
c=con.cursor()
# i=int(input("enter the id"))
# n=input ("enter the name")
# a=int(input("enter the age"))
# c.execute('insert into person(id, name, age) values(%s, %s, %s)', (i,n,a))
# con.commit()
# print(" inserted")

i=int(input("Enter the id"))
k=(c.execute("select * from person where id=%s",(i,)))
print(k)


