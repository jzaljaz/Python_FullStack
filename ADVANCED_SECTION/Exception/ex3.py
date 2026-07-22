import math
n=1;
while True:
    try:
        x=int(input("Enter a number"))
        print(math.factorial(x))
        break
    except:
        print("Invalid output")
