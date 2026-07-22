import sqlite3
con=sqlite3.connect('company.db')
# command='''create table employee(empid int primary key NOT NULL,name varchar(20),age int,salary int,designation varchar(20),place varchar(20))'''
# con.execute(command)
#con.execute('''delete from employee where empid=0''')
#con.commit()
# k=con.execute('''select * from employee where empid=101''')
# print(k.fetchall())

#OR AND IN NOT =,!=,>,<,>=,<=



#LIKE
# k=con.execute('''select * from employee where name like "J%"''')
# print(k.fetchall())

# k=con.execute('''select * from employee where name like "Jo___"''')
# print(k.fetchall())

# k=con.execute('''select * from employee where name like "%y%"''')
# print(k.fetchall())



#BETWEEN

# k=con.execute('''select * from employee where salary between 35000 and 40000''')
# print(k.fetchall())

#IN

# k=con.execute('''select * from employee where name in ("Jazal","Joyal")''')
# print(k.fetchall())



#LIMIT AND OFFSET
#LIMIT LIMITS NO OF ROWS IN A TABLE TO BE FETCHED
# k=con.execute('''select * from employee limit 1''')
# print(k.fetchall())


#OFFSET SKIPS THE NO OF OFFSETS IN THE TABLE
# k=con.execute('''select * from employee limit 1 offset 3''')
# print(k.fetchall())


#ORDER BY
# k=con.execute('''select * from employee ORDER BY AGE''')
# print(k.fetchall())

# k=con.execute('''select * from employee ORDER BY NAME''')
# print(k.fetchall())

# k=con.execute('''select * from employee ORDER BY SALARY DESC''')
# print(k.fetchall())

# k=con.execute('''select * from employee ORDER BY SALARY''') #IN ASCENING ORDER
# print(k.fetchall())


#DISTINCT TO REMOVE DUPLICATES
# k=con.execute('''select DISTINCT(place) from employee ''')
# print(k.fetchall())

# k=con.execute('''select * from employee where place not in ('ekm') ''')
# print(k.fetchall())

# con.execute('''delete from employee where empid=101 ''')
# k=con.execute('''select * from employee ''')
# print(k.fetchall())
# con.commit()

con.execute('''update employee set name="Jazal" where empid=103 ''')
k=con.execute('''select * from employee ''')
print(k.fetchall())
con.commit()