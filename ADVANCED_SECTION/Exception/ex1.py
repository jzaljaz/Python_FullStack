try:
    n1=int(input("ENter the number"))
    n2=int(input("ENter the number"))
    print("sum:",n1+n2)
except:
    print("Invalid input")
else:
    print("No exception")
finally:
    print("Finally block executed")
