'''
TYPES OF INHERITANCE:

-Single inheritance

-Multiple inheritance

-Multilevel inheritance

-Hierarchical inheritance

'''

##Single Inheritance: In single inheritance, a child class inherits from a single parent class. This is the most basic form of inheritance.

# example:

'''
class Parent:
    def parent_method(self):
        print("This is the parent method.")

class Child(Parent):
    def child_method(self):
        print("This is the child method.")

child1 = Child()
child1.parent_method()  # Output: This is the parent method.
child1.child_method()   # Output: This is the child method.

'''

##Multiple Inheritance: In multiple inheritance, a child class inherits from more than one parent class.
# This allows the child class to have access to the attributes and methods of all the parent classes.

# Example:
'''

class Employee:
    def __init__(self, name, id):
        self.name = name
        self.id = id

    def get_details(self):
        print(f"Employee Name: {self.name}, ID: {self.id}")

class coder:
    language = "Python"
    def __init__(self, language):
        self.language = language 

class programmer(Employee, coder):
    company = "Google"
    def showLanguage(self):
        print(f"The name is {self.name} and the company is {self.company} and he is good with {self.language}")

# In this example, the programmer class inherits from both Employee and coder classes.
# The programmer class can access the get_details method from the Employee class and the language attribute from the coder class.

a=programmer("Romman", 123)
a.get_details()  # Output: Employee Name: Romman, ID: 123
a.showLanguage()  # Output: The name is Romman and the company is Google and he is good with Python

'''


##Multilevel Inheritance: In multilevel inheritance, a child class inherits from a parent class, then another child class 
# inherits from the first child class. This creates a chain of inheritance.

# Basically When a child class becomes a parent for another child class, it is called multilevel inheritance.

# Example:

'''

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

class senior_programmer(programmer):
    def showExperience(self):
        print(f"The name is {self.name} and the company is {self.company} and he has {self.experience} year of experience")

# In this example, the senior_programmer class inherits from the programmer class, which in turn inherits from the Employee class.
# The senior_programmer class can access the get_details method from the Employee class and the show Language method from the programmer class.

a=senior_programmer("Romman", 123)
a.language = "Python"
a.experience = 5
a.get_details()  # Output: Employee Name: Romman, ID: 123
a.showLanguage()  # Output: The name is Romman and the company is Google and he is good with Python
a.showExperience()  # Output: The name is Romman and the company is Google and he has 5 year of experience


'''

##Hierarchical Inheritance: In hierarchical inheritance, multiple child classes inherit from a single parent class. 
# This allows for code reuse and promotes a clear organizational structure.

# Example:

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

class designer(Employee):
    company = "Google"
    def showDesignTool(self):
        print(f"The name is {self.name} and the company is {self.company} and he is good with {self.design_tool}")


# In this example, both the programmer and designer classes inherit from the Employee class.
# Both classes can access the get_details method from the Employee class, but they have their own unique methods (showLanguage and showDesignTool) that are specific to their roles.

a=programmer("Romman", 123)
a.language = "Python"
a.get_details()  # Output: Employee Name: Romman, ID: 123
a.showLanguage()  # Output: The name is Romman and the company is Google and he is good with Python

b=designer("Ahsan", 456)
b.design_tool = "Figma"
b.get_details()  # Output: Employee Name: Ahsan, ID: 456
b.showDesignTool()  # Output: The name is Ahsan and the company is Google and he is good with Figma


