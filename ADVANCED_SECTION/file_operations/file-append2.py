#write a program to read from a file and append it to another file
'''
f=open("text.txt","r")
text1=f.readlines()
f1=open('text2.txt','a')
f1.writelines(text1)

write a prgrm to
a) write students name to tsd.txt
b) append a new student name to std.txt
c) print the names
'''

f=open('students.txt','w')
li=['jazal\n','georgy\n','gokul\n']   #find and learn how to add \n to a user inputed text auto
f.writelines(li)
f2=open('students.txt','a')
f2.writelines("Joyal")
f3=open('students.txt','r')
display=f3.read()
print(display)


