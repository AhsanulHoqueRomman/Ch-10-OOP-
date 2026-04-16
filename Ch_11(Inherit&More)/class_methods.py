'''
A class method is a method which is bound to the class and not the object of the class.
If we want to define a method that is not connected to any object of the class, but rather to the class itself, we can use a class method.
Class methods are defined using the @classmethod decorator and take cls as the first parameter instead of self.
The cls parameter refers to the class itself, and it can be used to access class attributes and other class methods.

'''
#Example:

'''
class Employee:
    company = "Google"

    def __init__(self, name, id):
        self.name = name
        self.id = id

    @classmethod
    def get_company(cls):
        print(f"The company is {cls.company}")

# We can call the class method using the class name or an instance of the class.
Employee.get_company()  # Using class name

emp = Employee("Romman", 123)
#But if we change the class attribute using the object of the class, it will not change the original value of the class attribute
#  if we call the class method using the class name. It will only change the value for that particular object.

emp.company = "Microsoft"  # Changing the class attribute but it will return the original value of the class attribute when we call the class method.
emp.get_company()  # Using object of the class

'''


#Another example is:

class Employee:
    company = "Google"

    def __init__(self, name, id):
        self.name = name
        self.id = id

    def get_details(self):
        print(f"Employee Name: {self.name}, ID: {self.id}, Company: {self.company}")
    

    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company       
        print(f"Company changed to {cls.company}")    


class programmer(Employee):
    def showLanguage(self):
        print(f"The name is {self.name} and the company is {self.company} and he is good with {self.language}")


class senior_programmer(programmer):
    def showExperience(self):
        print(f"The name is {self.name} and the company is {self.company} and he has {self.experience} year of experience")



a = senior_programmer("Romman", 123)

a.language = "Python"
a.experience = 5

# Before changing company
a.get_details()
a.showLanguage()
a.showExperience()
# a.change_company("Microsoft")  # Using object of the class to change company

# Change company using class method
Employee.change_company("Microsoft")

print("\nAfter changing company:\n")

# After changing company
a.get_details()
a.showLanguage()
a.showExperience()

#If we want to call the class method using the object of the class, it will return the original value of the class attribute 
# because the class method is bound to the class and not the object of the class.

# a.change_company("Microsoft")  # Using object of the class to change company
# a.get_details()  # it will show the compamy as Microsoft because we have changed the company using the class method.
# a.showLanguage()