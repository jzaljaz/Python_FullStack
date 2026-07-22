'''#find the number of lines in a file.txt
f=open('file.txt','r')
cont=f.readlines()
print(len(cont))


#find the number of words in a file.txt

f2=open("file.txt",'r')
cont2=f2.read().split()
print(len(cont2))



#program to display last 5 lines in a file.txt
f3=open('file.txt','r')
cont3=f3.readlines()
cnt=5
for i in cont3[::-1]:
    cnt-=1
    if cnt>-1:
        print(i,end=" ")





# #program to change the content of second line in a file.txt
f4=open("file.txt",'r')
content3=f4.readlines()
content3[1]="updated line\n"
f4=open('file.txt','w')
f4.writelines(content3)



# #progran to search a particular word inside the file.txt
f5=open('file.txt','r')
cnt5=f5.read().split()
if "a" in cnt5:
    print("a is present")




# #find the number of letters,digits and spaces inside the file.txt
f6=open('file.txt','r')
cnt6=f6.read()
dig,al,sp=0,0,0;
for i in cnt6:
    if i.isdigit():
        dig+=1
    elif i.isalpha():
        al+=1
    elif i.isspace():
        sp+=1
print("digit=",dig,"alpha=",al,"space=",sp)



#reverse the lines in a file.txt
f7=open('file.txt','r')
cnt7=f7.readlines()
cnt7.reverse()
f7=open('file.txt','w')
f7.writelines(cnt7)






# A file.txt total_students.txt contains the names of all students in a class, and a file.txt passed_students.txt contains the names of students who passed the exam.
# Write a Python program to:
# Read the names from both files.
# Find the students who did not pass.
# Write their names to a new file.txt named failed_students.txt, one name per line.
ts=open('total_students.txt','r')
ttl_stds=ts.readlines()
ps=open('passed_students.txt','r')
ps_stds=ps.readlines()
print(ps_stds)
fail=[]
for i in ttl_stds:
    if i not in ps_stds:
        fail.append(i)
print(fail)
fs=open('failed_students.txt','w')
fs.writelines(fail)

#or

#no need to create a list just directly write to a file


# Two files, swiggy.txt and zomato.txt, contain the names of food items ordered from each platform.
# Write a Python program to read words from swiggy.txt and zomato.txt, combine them, and count how many times each word appears. Store the result in a dictionary and print it.
s=open('swiggy.txt','r')
swiggy=s.read().split()
print(swiggy)
z=open('zomato.txt','r')
zomato=z.read().split()
print(zomato)
li=swiggy+zomato
d={}
for i in li:
    d[i]=li.count(i)
print(d)

'''
# A file.txt marks.txt contains the names and marks of students as shown below:
# Anu 80
# Rahul 65
# Meera 90
# Arun 70
# Write a Python program to read the file.txt and write the names of students who scored more than 75 marks into a file.txt named names.txt.

m=open('marks.txt', 'r')
mark=m.readlines()
m2=open('names.txt', 'w')
print(mark)
for i in mark:
    r=i.split()
    print(r)
    if int(r[1])>75:
        m2.write(r[0])


