try:
    n1=int(input("ENter the number"))
    n2=int(input("ENter the number"))
    print(x)
    print("division:",n1/n2)
except ValueError:
    print("Enter valid input")
except ZeroDivisionError:
    print("Cannot be divided by 0")
except:
    print("Invalid input")
