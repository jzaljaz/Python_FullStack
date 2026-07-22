'''
'.write a program that takes a number as input from user and finds the factorial of
 that number using math.factorial().use a try -except block to handle the value error
if user inputs a number/character input


2.Write a Python program to create a simple calculator that performs addition,
subtraction, multiplication and division based on user choice. Handle invalid inputs
and division by zero using exception handling.

3write a program to open a file (text file) in read mode
if the file does not exist catch the file exception
print the error message file does not
exist

import math
try:
    n=int(input("Enter the number:"))
    print(math.factorial(n))
except ValueError:
    print("Enter a invalid value")
except ModuleNotFoundError:
    print("2")
except:
    print("Error")

'''
while True:
    try:
        n = int(input("enter 1 for add,2 for sub, 3 for div,other to exit"))
        a=int(input("number 1"))
        b=int(input("number 2"))

    except ValueError:
        print("Entert a valid number")
    except:
        print("error")
    if n==1:
        try:
            print("sum",a+b)
        except ValueError:
            print("Entert a valid number")
        except:
            print("error")
    elif n==2:
        try:
            print("diff",a-b)
        except ValueError:
            print("Entert a valid number")
        except:
            print("error")
    elif n==3:
        try:
            print("div",a/b)
        except ZeroDivisionError:
            print("Cannot be divided by 0")
        except:
            print("error")
    else:
        exit()


# try:
#     n=input("Enter file name to be fetched")
#     f=open(n,'r')
#     content=f.read()
#     print(content)
# except FileNotFoundError:
#     print("File doesnt exist")






