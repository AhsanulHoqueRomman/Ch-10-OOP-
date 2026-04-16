'''

Sometimes we need a function that does not use the self-parameter.
That means that function does not need object or it's property.And we don't have to pass object in that function.

Static method is also a decorator.

'''

class Employee():                       
    language="py"                      
    salary = 300000

    def getInfo(self):
        print(f"The name is:{self.name} & The language is:{self.language} & The salary is:{self.salary}")

        
    @staticmethod                  #If we use @staticmethod before creating the method then it dosen't require to pass object.
    def greetings():
        name1= "Romman"
        print(f"Good morning,{name1}")

Romman = Employee()                     
Romman.name= "Romman"                   
Romman.language ="Java"                 



Romman.getInfo()
# Employee.getInfo(Romman)             

# Romman.greetings()                    
Employee.greetings()      