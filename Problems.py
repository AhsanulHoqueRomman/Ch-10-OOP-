
#1. Create a class “Programmer” for storing information of few programmers working at Microsoft.

'''
class Programmer():
    company = "Microsoft"

    def __init__(self, name, salary, language):
        self.name = name
        self.salary = salary
        self.language = language



Romman = Programmer("Romman", 500000, "Python")

print(Romman.name + " is a programmer who works at " + Programmer.company + " and his salary is " + str(Romman.salary) + " and he knows " + Romman.language)

Ahsan = Programmer("Ahsan", 400000, "Java")

print(Ahsan.name + " is a programmer who works at " + Programmer.company + " and his salary is " + str(Ahsan.salary) + " and he knows " + Ahsan.language)

'''

#2. Write a class “Calculator” capable of finding square, cube and square root of a number.

'''
class calculator():
    def __init__(self, num):
        self.num = num

    def square(self):
        return self.num ** 2

    def cube(self):
        return self.num ** 3

    def squareroot(self):
        return self.num ** 1/2
    
n= int(input("Enter a number: "))
calc = calculator(n)

print(f"The square of {n} is: {calc.square()}")
print(f"The cube of {n} is: {calc.cube()}")
print(f"The square root of {n} is: {calc.squareroot()}")

'''


#3. Create a class with a class attribute a; create an object from it and set ‘a’ directly using ‘object.a = 0’. Does this change the class attribute?

'''
class MyClass():
    a=10

obj= MyClass()
print("Before changing the value of class attribute a:", obj.a)

obj.a=0
print("After changing the value of class attribute a:", obj.a)

print("Class attribute a is still:", MyClass.a)

#The answer is No, it does not change the class attribute because when we set obj.a = 0, it creates an instance attribute 'a' for that particular object 'obj' and it does not affect the class attribute 'a' which is still 10.

'''


#4. Add a static method in problem 2, to greet the user with hello.


'''
class calculator():
    def __init__(self, num):
        self.num = num

    def square(self):
        return self.num ** 2

    def cube(self):
        return self.num ** 3

    def squareroot(self):
        return self.num ** 0.5
    
    @staticmethod
    def greetings():
        name1= input("Enter your name: ")
        print(f"Good morning,{name1}")

n= int(input("Enter a number: "))
calc = calculator(n)

print(f"The square of {n} is: {calc.square()}")
print(f"The cube of {n} is: {calc.cube()}")
print(f"The square root of {n} is: {round(calc.squareroot(), 2)}")

calculator.greetings()

'''


#5. Write a Class ‘Train’ which has methods to book a ticket, get status (no of seats) and get fare information of train running under Bangladesh Railways.

'''
class Train():

    def __init__(self, name, total_seats, fare):
        self.name = name
        self.total_seats = total_seats
        self.fare = fare

    def book_ticket(self):
        if (self.total_seats > 0):
            print(f"Your ticket for {self.name} is booked successfully!")
            self.total_seats = self.total_seats - 1
        else:
            print(f"Sorry, no seats available for {self.name}.")

    def get_status(self):
        print(f"Number of seats available for {self.name}: {self.total_seats}")

    def get_fare_info(self):
        print(f"The fare for {self.name} is: {self.fare} BDT")

train1 = Train("Subarna Express", 20, 500)
train1.book_ticket()
train1.get_status()
train1.get_fare_info()

'''


#6. Create a class “Circle” and initialize it with radius. Make two methods getArea and getCircumference inside this class.

'''
class Circle():

    def __init__(self, radius):
        self.radius = radius

    def getArea(self):
        return 3.14 * self.radius ** 2

    def getCircumference(self):
        return 2 * 3.14 * self.radius
    
radius = float(input("Enter the radius of the circle: "))
circle = Circle(radius)

print(f"The area of the circle with radius {radius} is: {round(circle.getArea(), 2)}")

print(f"The circumference of the circle with radius {radius} is: {round(circle.getCircumference(), 2)}")

'''


#7. Create a class “Employee” and initialize it with name and salary. Make a method to display the name and salary, and a method to increase the salary by a certain percentage.

'''
class Employee():

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_info(self):
        print(f"Employee Name: {self.name} & Salary: {self.salary} BDT")
        

    def increase_salary(self, percentage):
        self.salary = self.salary + (self.salary * percentage / 100)
        print(f"Salary increased by {percentage}%. And New Salary: {self.salary} BDT")

employee1 = Employee("Romman", 500000)
employee1.display_info()

percentage = float(input("Enter the percentage to increase the salary: "))
employee1.increase_salary(percentage)

'''
