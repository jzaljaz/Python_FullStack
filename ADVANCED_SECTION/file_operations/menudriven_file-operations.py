
def file_read():
    file=input("enter filename:")
    f=open(file,'r')
    content=f.read()
    print(content)
    f.close()

def file_write():
    file = input("enter filename:")
    f=open(file,'w')
    f.write("Just overwritten content")
    f.close()
def file_append():
    file = input("enter filename:")
    f=open('file,'a')
    f.write(" appended with old content")

def file_search():
    file = input("enter filename:")
    key=input("Enter element to be searched:")
    f=open(file,'r')
    content=f.read()
    li=content.split()
    if key in li:
        print("Element found")
    else:
        print("Element not found")

def file_delete():
    import os
    x=input("enter the name of file to be deleted")
    os.remove(x)

while(True):
    print("Enter 1 for file Read")
    print("Enter 2 for file Write")
    print("Enter 3 for file Append")
    print("Enter 4 for file Search")
    print("Enter 5 for file Delete")
    print("Enter any other for Exit")
    ch=int(input("Enter your choice:"))
    if ch==1:
        file_read()
    elif ch==2:
        file_write()
    elif ch==3:
        file_append()
    elif ch==4:
        file_search()
    elif ch==5:
        file_delete()
    else:
        exit()
