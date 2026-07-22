class Parent:
    def m1(self):
        print("In parent class m1")
    def m2(self):
        print("In parent class m2")
p=Parent()
#print(p)
#p.m1()
#p.m2()
class Child(Parent):
    def m3(self):
        print("In child class m3")
    def m1(self):
        super().m1()    # to completely modify or extend the functionality of parent
                            #method overriding
                            #both parent ntem childntem work aavm
        print("In child class m1")
c=Child()
c.m1()
c.m3()
