 #1.Create a class named Movie with attributes moviename,year,language,director,rating
# and methods display_details() and update_rating()
'''
class Movie:
    def __init__(self):
        self.moviename=input("Enter movie name:")
        self.year=int(input("Enter Year"))
        self.language=input("Enter movie lang:")
        self.director=input("Enter movie director:")
        self.movierating=float(input("Enter movie rating in 5:"))
    def display_details(self):
        print(self.moviename)
        print(self.year)
        print(self.language)
        print(self.director)
        print(self.movierating)
    def update_rating(self):
        self.movierating = float(input("Enter updated movie rating in 5:"))



m=Movie()
m.display_details()
m.update_rating()
m.display_details()


'''

# 2.Create a Python program using Hierarchical Inheritance for a vehicle management system.
#
# Create a parent class Vehicle with the attributes brand, model, color, and year.
# Add a method display() in the Vehicle class to display these details.
# Create two child classes:
# Car with an additional attribute mileage
# Bike with an additional attribute cc
# Override the display() method in both child classes to display the vehicle details along with their respective additional attributes.
# Create objects of both classes, accept input from the user, and display the details.
#


class Vehicle:
    def __init__(self):
        self.brand=input("enter vehicle brand")
        self.model=input("enter vehicle model")
        self.color=input("enter vehicle color")
        self.year=input("enter vehicle release year")
    def display(self):
        print(self.brand,self.model,self.color,self.year)
class Car(Vehicle):
    def __init__(self):
        super().__init__()
        self.mileage=int(input("Enter mileage"))

    def display(self):
        print(self.brand,self.model,self.color,self.year,self.mileage)
class Bike(Vehicle):
    def __init__(self):
        super().__init__()
        self.cc=int(input("Enter cc"))
    def display(self):
        print(self.brand,self.model,self.color,self.year,self.cc)
v=Vehicle()
v.display()
c=Car()
c.display()
b=Bike()
b.display()
