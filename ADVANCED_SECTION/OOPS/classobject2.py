class Employee:
    def __init__(self):
        self.empid=int(input("Enter empid"))
        self.name=input("enter employee name")
        self.age=int(input("enter employee age"))
        self.salary=int(input(" enter employee salary"))
        self.designation = input("Enter designation:")
        self.place=input("Enter the place")
    def getsalary(self):
        print(self.salary)
    def showpersonal_details(self):
        print(self.name,self.age,self.place)
e=Employee()
e.getsalary()
e.showpersonal_details()