class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def show(self):
        print(self.name,self.age)
p1=Person("Jazal",22)
p2=Person("Ishan",15)
p1.show()
p2.show()

#or
print(p1.name,p1.age,p2.name,p2.age)