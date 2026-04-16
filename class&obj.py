#Solving a problem by creating object is one of the most popular approaches in programming. This is called object-oriented programming.
# This concept focuses on using reusable code (DRY Principle).DRY = Don’t Repeat Yourself

#Class:
'''
A class is a blueprint for creating object.
For example- An empty form is a blueprint and it is called class but whenever
a student fill that form it becomes his form that means "Object"

Syntax: 
class Employee: #Class name is written in pascal case 
    # Methods & Variables

'''

#Object:

'''
An object is an instantiation of a class. When class is defined, a template (info) is defined.
Memory is allocated only after object instantiation.

Class = Design
Object = Real thing made from design
Creating object from class = Instantiation

Objects of a given class can invoke the methods available to it without revealing the 
implementation details to the user-Abstractions & Encapsulation!

Class → Employee
Attributes → name, age, salary
Methods → getSalary(), increment()

'''

class Employee():                  #Creating a class
    language="py"                  #This is a class attribute
    salary = 300000

Romman = Employee()                #Creating a object of the class
Romman.name= "Romman"              #This is an instance/object attribute.
print(Romman.name, Romman.language, Romman.salary)


Rumman = Employee()                #Creating another object of the class
Rumman.name= "Rumman"
print(Rumman.name, Rumman.language, Rumman.salary)      

# Here,name is instance/object attribute and language,salary are class attributes as they directly belong to the class.

'''
Instance attributes, take preference over class attributes during assignment & retrieval.
Instance attributes are a property of a particular object.

When looking up for Romman.attribute it checks for the following:
1) Is attribute present in object? Then prefer it otherwise,
2) Is attribute present in class? 

'''

class Employee():                  #Creating a class
    language="py"                  #This is a class attribute
    salary = 300000

Romman = Employee()                #Creating a object of the class
Romman.name= "Romman"              #This is an instance/object attribute.
Romman.language ="Java"            #This instance/object attribute will be prefered more than class attributes.

print(Romman.name, Romman.language, Romman.salary)



