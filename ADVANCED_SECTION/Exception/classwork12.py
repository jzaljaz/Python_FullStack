
# 1.Write a program to ask the user for a number.
#     If the input is not a number, ask again until correct input is given.
'''
while True:
    try:
        x=int(input("Enter a number"))
        break
    except:
        print("Invalid output")




# 2.write a program to replace all spaces in a file with underscores.
n="  jazal  "
n=n.replace(" ","_")
print(n)


# 3.Write a program to
#     a.Write 5 student names into a file line by line.
#     b.Append new student names to an existing file.
#     c.Read and display all contents of a file.
f=open('File.txt','w')
li=["Jazal\n","Joyal\n","Johan\n","Gokul\n","Georgy\n"]
f.writelines(li)
name=input("Enter name of next student")
j=open('File.txt','a')
j.writelines(name)
j.close()
ff=open('File.txt','r')
content=ff.read()
print(content)



# 4.Create a class Calculator with attributes num1,num2 and methods add, subtract, multiply, divide.

class Calculator:
    def __init__(self):
        self.n1=int(input("enter num1"))
        self.n2 = int(input("enter num2"))
    def add(self):
        print(self.n1+self.n2)
    def sub(self):
        print(self.n1-self.n2)
    def mul(self):
        print((self.n1*self.n2))
    def div(self):
        print((self.n1/self.n2))
c=Calculator()
c.add()
c.sub()
'''
# Create two classes, Category and Product.
# The Category class should have the attribute category_name.
# The Product class should have the attributes product_name, price, and quantity.
# Create object of Product class and display the product details along with its category name.
# and display the total price of product object,


class Category:
    def __init__(self):
        self.category_name=input("Enter::::")

class Product(Category):
    def __init__(self):
        super().__init__()
        self.prd_name=input("Enter Product name::::")
        self.price=int(input("Enter Product price::::"))
        self.quantity=int(input("Enter Product quantity::::"))
    def display(self):
        print(self.prd_name,"  ",self.price," ",self.quantity,"  ",self.category_name)
        print("Total price :::::::",self.price*self.quantity)
p=Product()
p.display()