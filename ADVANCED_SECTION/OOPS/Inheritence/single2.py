class Person:
    def __init__(self):
        self.name=input("Enter your name:")
        self.age=input("Enter your age:")
    def showdetails(self):
        print("Name:",self.name)
        print("Age:",self.age)

class Student(Person):
    def __init__(self):
        super().__init__()  #both parent and childs
        self.rollno=int(input("Enter your roll no:"))
        self.marks=int(input("Enter your marks"))
    def showdetails(self):
        super().showdetails()
        print("Roll no:",self.rollno)
        print("Marks:",self.marks)
s=Student()
s.showdetails()
