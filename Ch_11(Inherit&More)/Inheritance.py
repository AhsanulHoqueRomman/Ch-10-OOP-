
'''
Inheritance is a fundamental concept in object-oriented programming (OOP) that allows a new class (called a child or subclass)
to inherit properties and behaviors (attributes and methods) from an existing class (called a parent or superclass). 
This promotes code reusability and establishes a natural hierarchical relationship between classes.

In Python, we can create a subclass by defining a new class and specifying the parent class in parentheses.
Here's a simple example to illustrate inheritance in Python:

'''

'''
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        pass

class Dog(Animal):      #By inheriting from the Animal class, the Dog class can use the __init__ method to set the name attribute without needing to redefine it. 
    def speak(self):
        return f"{self.name} says Woof!"

class Cat(Animal):      #By inheriting from the Animal class, the Cat class can use the __init__ method to set the name attribute without needing to redefine it.
    def speak(self):
        return f"{self.name} says Meow!"

# Usage
dog = Dog("Buddy")
cat = Cat("Whiskers")

print(dog.speak())  # Output: Buddy says Woof!
print(cat.speak())  # Output: Whiskers says Meow!

'''

#Another example is:


class Employee:
    def __init__(self, name, id):
        self.name = name
        self.id = id

    def get_details(self):
        print(f"Employee Name: {self.name}, ID: {self.id}")
    
class programmer(Employee):
    company = "Google"
    def showLanguage(self):
        print(f"The name is {self.name} and the company is {self.company} and he is good with {self.language}")

# We can use the method and attributes of ‘Employee’ in ‘Programmer’ class.
# Also, we can overwrite or add new attributes and methods in ‘Programmer’ class.

a=programmer("Romman", 123)
a.language = "Python"
a.get_details()  # Output: Employee Name: Romman, ID: 123
a.showLanguage()  # Output: The name is Romman and the company is Google and he is good with Python





