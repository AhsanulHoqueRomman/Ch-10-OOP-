'''
Constructor is a special method which is first run as soon as the object is created.
__init__() method is also known as constructor.

__init__() is a special method which is first run as soon as the object is created.
It takes ‘self’ argument and can also take further arguments.

__init__() is a special method named dunder method which is automatically called.
Dunder method starts with double underscore and ends with double underscore.(__init__(), __str__(), __repr__() etc. are dunder methods)
Dunder method is also known as magic method.

Defining __init__() method is optional but if we want to initialize the instance attributes then we have to define it.

'''


class Employee():                       
    language="py"                      
    salary = 300000

    def getInfo(self):
        print(f"The name is:{self.name} & The language is:{self.language} & The salary is:{self.salary}")

    def __init__(self, name, salary, language):
        self.name= name                 #Here we are creating instance attributes and assigning the values to them which we are passing in the __init__() method.
        self.salary= salary
        self.language= language
        print("I am creating a object")     #This line will be printed as soon as we create an object of the class because 
                                            #__init__() method is automatically called when we create an object of the class which is also known as constructor and dunder method.


    @staticmethod                  
    def greetings():
        name1= "Romman"
        print(f"Good morning,{name1}")


Romman = Employee("Romman", 500000, "Javascript")               #When we create an object of the class then we have to pass the arguments 
                                                                # which are in the __init__() method otherwise it will give an error.
# Romman.name= "Romman"                   

Romman.getInfo()

Employee.greetings()


    