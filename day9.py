# what is oop?
# oop is a way of writing code using objects and classes.


# key concepts of oops

# 1. Class 
# Blueprint (design)

# EX:
#Class Student:

#
#2. Object
#  Instance of a class

# s1 = student

# "Class = design, Object = real thing"


# 3. Constructor (__init__)
# Automatically runs when object is created

# Class Student:
def __init__(self, name):
     self.name = name

# s1 = Student()

# "Class = design, object = rael thing"

# 3. constructor (__init__)
# Automatically runs when object is created

# example:
class Student:
 def __init__(self, name):
      self.name = name

s1 = Student("Jyoti")
print(s1.name)


# 4. self keyword
# Refers to current object

class Car:
    def __init__(self, brand):
        self.brand = brand   # Assign value to current object

    def drive(self):
        print("Driving", self.brand)


car1 = Car("Toyota")
car2 = Car("BMW")

car1.drive()   # Driving Toyota
car2.drive()   # Driving BMW

# 5. Methods (Functions inside class)

class Student:
     def greet(self):
         print ("Hello")
     
     def greet_name(self):
        print (f"Hello (self. name)")

s1 = Student()
s1.greet()

# full example:

class Student:
     def __init__(self, name):
        self.name = name

     def greet(self):
        print(f"Hello {self.name}")

s1 = Student("Jyoti")
s1.greet()

# Task 1:
# create  a Class "Car" with constructor to initialize "brand"
# and a method "drive" that prints "Driving" {brand}.

class Car:
    def __init__(self, brand):
        self.brand = brand

    def drive(self):
        print(f"Driving {self.brand}")


# Example usage:
car1 = Car("Toyota")
car1.drive()

 # Task 2:

class Employees:
    def __init__(self, first_name, last_name, age, role, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.role = role
        self.salary = salary

    def work(self):
        print(f"{self.first_name} {self.last_name} is working as {self.role} with salary {self.salary}")
emp1 = Employees("John", "Doe", 30, "Software Engineer", 50000)
emp1.work()

#2.Create a class "employee" with constructor to "initialize" "first name ", "last name ","age", and "role" and "salary" and a method "work" that prints "{first name} {last name}" is working as {role} with salary {salary}:

class Employee:
    def __init__(self, first_name, last_name, age, role, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.role = role
        self.salary = salary

    def work(self):
        print(f"{self.first_name} {self.last_name} is working as {self.role} with salary {self.salary}")


first_name=input("enter first_name:")
last_name=input("enter last_name:")
age=input("enter age:")
role=input("enter role:")
salary=input("enter salary:")

emp1 = Employee("first_name", "last_name", age, "role", salary)
emp1.work()
