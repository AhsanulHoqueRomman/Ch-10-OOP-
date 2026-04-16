'''
We have seen some of the built-in decorators in Python, such as @staticmethod and @classmethod. 

##Static methods are methods that belong to a class rather than an object of the class. 
Sometimes we need a function that does not use the self-parameter.
That means that function does not need object or it's property.And we don't have to pass object in that function.Then we can use static method. 
Static methods are defined using the @staticmethod decorator.

##Class methods are methods that are bound to the class and not the instance of the class. 
They can modify the class state that applies across all instances of the class. Class methods are defined using the @classmethod decorator.


##Property decorators: Property decorators are used to define getter, setter, and deleter methods for class attributes. 
They allow us to access and modify class attributes as if they were regular attributes, while still providing the benefits of encapsulation and 
data validation. 
Property decorators are defined using the @property decorator for getter methods, and the @<property_name>.setter and 
@<property_name>.deleter decorators for setter and deleter methods, respectively.
Property decorators are useful for controlling access to class attributes and ensuring that they are used correctly.
Property decorators can also be used to create read-only attributes, which can be useful for preventing accidental modification of important data.

'''

#Ex:

'''

class Employee:
    a=1


    # @classmethod
    # def show(cls):
    #     print(f"The value of a is {cls.a}")

    @property
    def name(self):
        return f"{self.fname} {self.mname} {self.lname}"
    
    @name.setter
    def name(self, value):
        self.fname = value.split()[0]  # Assuming the name is in the format "First Last"
        self.mname = value.split()[1]  
        self.lname = value.split()[2]  

romman = Employee()

romman.name = "Ahsan Hoque Romman"
print(romman.fname)
print(romman.mname)
print(romman.lname)

# romman.show()

'''

#another example of property decorator and setter with validation


class Employee:

    def __init__(self, name, basic_salary, bonus_percent):
        self.name = name
        self.basic_salary = basic_salary
        self._bonus_percent = bonus_percent

    # Property (Getter)
    @property
    def bonus_percent(self):
        return self._bonus_percent

    # Setter with validation
    @bonus_percent.setter
    def bonus_percent(self, value):
        if (value < 0):
            print("Bonus cannot be negative!")
        else:
            self._bonus_percent = value

    # Calculated property
    @property
    def total_salary(self):
        return self.basic_salary + (self.basic_salary * self._bonus_percent / 100)


emp = Employee("Romman", 50000, 10)

print("Employee:", emp.name)
print("Bonus %:", emp.bonus_percent)
print("Total Salary:", emp.total_salary)

# Trying to change bonus
emp.bonus_percent = 20
print("Updated Bonus %:", emp.bonus_percent)
print("Updated Total Salary:", emp.total_salary)





