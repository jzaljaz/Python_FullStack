from abc import ABC,abstractmethod
class Employee(ABC):
    def __init__(self):
        self.name=input("Enter employee name")
        self.empid=int(input("Enter employee id"))
        self.age=int(input("Enter employee age"))
    @abstractmethod
    def calc_salary(self):
        pass
class Fulltime(Employee):
    def __init__(self):
        super().__init__()
        self.monthlysalary=int(input("Enter your monthly salary"))
    def calc_salary(self):
        print("Salary of Full time Employee",self.name,"(",self.empid ,") is",self.monthlysalary)
class Parttime(Employee):
    def __init__(self):
        super().__init__()
        self.hours=int(input("Enter employee working hours"))
        self.rate=int(input("Enter rate per hour "))
    def calc_salary(self):
        print("Salary of Part time Employee",self.empid," ",self.name,"is",self.hours*self.rate)
f=Fulltime()
f.calc_salary()
p=Parttime()
p.calc_salary()