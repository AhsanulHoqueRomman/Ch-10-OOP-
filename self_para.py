#SELF PARAMETER

'''
self refers to the instance of the class. It is automatically passed with a function call from an object.

'''

class Employee():                        #Creating a class
    language="py"                        #This is a class attribute
    salary = 300000

    def getInfo(self):
        print(f"The name is:{self.name} & The language is:{self.language} & The salary is:{self.salary}")

        #We have to use self or whatever name we want because Employee.getInfo() takes 0 positional arguments but 1 was given.
        # We have to use self in a method whether we use it or not.
    
    def greetings(self):
        print(f"Good morning,{self.name}")

Romman = Employee()                     #Creating a object of the class
Romman.name= "Romman"                   #This is an instance/object attribute.
Romman.language ="Java"                 #This instance/object attribute will be prefered more than class attributes.

# print(Romman.name, Romman.language, Romman.salary)

Romman.getInfo()
# Employee.getInfo(Romman)              #Do the Similar as the previus line method calling.

# Romman.greetings()                    #Do the Similar as the next line method calling.
Employee.greetings(Romman)              