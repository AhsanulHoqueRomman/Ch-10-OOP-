'''
Super Method: A super method is a method that is defined in a parent class and can be called from a child class using the super() function.
This allows the child class to access and use the functionality of the parent class without having to rewrite the code.

super() method is used to access the methods of a super class in the derived class. It is commonly used in the __init__ method of a 
child class to call the __init__ method of the parent class, ensuring that the parent class is properly initialized.


super() is a built-in Python function used in inheritance to call a method from a parent class inside a child class. 
It is most commonly used to call the parent class’s __init__ method so that the parent’s attributes and initialization 
logic are executed when creating an object of the child class.

If a child class defines its own __init__ method and does not use super(), the parent class’s __init__ method will not run automatically. 
As a result, attributes that were supposed to be created in the parent class may not exist, which can lead to errors.

Python decides which method to run using a rule called Method Resolution Order (MRO). MRO defines the order in which Python searches for 
methods in a class hierarchy. Python starts searching from the child class first, then moves to the parent class, then the grandparent, 
and continues upward until it finds the method.

'''
#Example:

'''

class Employee:
    def __init__(self, name):
        self.name = name


class Programmer(Employee):
    def __init__(self, name, language):
        super().__init__(name)  # calling parent constructor
        self.language = language
        print(f"The name is {self.name} and he is good with {self.language}")


p = Programmer("Romman", "Python")

print(p.name)       
print(p.language)    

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

    def __init__(self, name, id, language):
        super().__init__(name, id)   # calling parent constructor
        self.language = language

    def showLanguage(self):
        print(f"The name is {self.name} and the company is {self.company} and he is good with {self.language}")


class senior_programmer(programmer):

    def __init__(self, name, id, language, experience):
        super().__init__(name, id, language)   # calling programmer constructor
        self.experience = experience

    def showExperience(self):
        print(f"The name is {self.name} and the company is {self.company} and he has {self.experience} year of experience")



a = senior_programmer("Romman", 123, "Python", 5)

a.get_details()
a.showLanguage()
a.showExperience()

