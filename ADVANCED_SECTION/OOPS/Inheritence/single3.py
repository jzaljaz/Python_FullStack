class Company:
    def __init__(self):
        self.companyname=input("ENter company name:")
    def showcompany(self):
        print("company name:",self.companyname)
class Employee(Company):
    def __init__(self):
        super().__init__()
        self.empid=int(input("Enter Employee id:"))
        self.empname=input("Enter Employee name:")
        self.empsalary=int(input("Enter employee salary"))
        self.empdesignation=input("Enter designation:")
    def get_salary(self):
        print("salary:",self.empsalary)

e=Employee()
e.showcompany()
e.get_salary()
