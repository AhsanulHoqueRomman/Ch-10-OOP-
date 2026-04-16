#1. Create a class (2-D vector) and use it to create another class representing a 3-D vector.

'''
class vector2D:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def show(self):
        print(f"Vector2D: ({self.x}i, {self.y}j)")

class vector3D(vector2D):
    def __init__(self, x, y, z):
        super().__init__(x, y)
        self.z = z

    def show(self):
        print(f"Vector3D: ({self.x}i, {self.y}j, {self.z}k)")

m= vector3D(1, 2, 3)
n= vector2D(4, 5)


print(m.z)
print(m.x)
print(m.y)

m.show()
n.show()

'''


#2. Create a class ‘Pets’ from a class ‘Animals’ and further create a class ‘Dog’ from ‘Pets’. Add a method ‘bark’ to class ‘Dog’.

'''
class Animals:
    def __init__(self, name):
        self.name = name

class pets(Animals):
    def __init__(self, name, owner):
        super().__init__(name)
        self.owner = owner

class Dogs(pets):

    def __init__(self, name, owner, breed):
        super().__init__(name, owner)
        self.breed = breed

    def bark(self):
        print(f"{self.name} says: Woof!")

dogu = Dogs("Leo" , "Romman" , "Labrador")
dogu.bark()

'''


#3. Create a class ‘Employee’ and add salary and increment properties to it. Create a method ‘apply_increment’ that increases the salary by the increment percentage.

'''
class Employee:

    def __init__(self, name, salary, increment):
        self.name = name
        self.salary = salary
        self.increment = increment

    def apply_increment(self):
        self.salary += self.salary * (self.increment / 100)
        print(f"{self.name}'s new salary after applying increment is: {self.salary}")

emp = Employee("Romman", 50000, 10)
emp.apply_increment()
        
'''


#4. Create a class ‘Employee’ and add salary and increment properties to it.
#Write a method ‘salaryAfterIncrement’ method with a @property decorator with a setter which changes the value of increment based on the salary.


'''
class Employee:
    def __init__(self, name, salary, increment):
        self.name = name
        self.salary = salary
        self.increment = increment

    @property
    def salaryAfterIncrement(self):
        return self.salary + (self.salary * (self.increment / 100))
    
    @salaryAfterIncrement.setter
    def salaryAfterIncrement(self, new_increment):
        self.increment = new_increment
        print(f"Increment updated to {self.increment}% for {self.name}")

emp = Employee("Romman", 50000, 10)
print(f"Salary after increment: {emp.salaryAfterIncrement}")
emp.salaryAfterIncrement = 20
print(f"Updated Salary after increment: {emp.salaryAfterIncrement}")

'''



#5. Write a class ‘Complex’ to represent complex numbers, along with overloaded operators ‘+’ and ‘*’ which adds and multiplies them.

'''
class Complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        return Complex(self.real + other.real, self.imag + other.imag)

    def __mul__(self, other):
        real_part = self.real * other.real - self.imag * other.imag
        imag_part = self.real * other.imag + self.imag * other.real
        return Complex(real_part, imag_part)

    def __str__(self):
        return f"{self.real} + {self.imag}i"
    
c1 = Complex(1, 2)
c2 = Complex(3, 4)

c3 = c1 + c2
c4 = c1 * c2
print(f"c1 + c2 = {c3}")
print(f"c1 * c2 = {c4}")

'''

#6. Write a class vector representing a vector of n dimensions. Overload the + and * operator which calculates the sum and the dot(.) product of them.

'''

class Vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        result = Vector(self.x + other.x, self.y + other.y, self.z + other.z)
        return result
    
    def __mul__(self, other):
        result = self.x * other.x + self.y * other.y + self.z * other.z
        return result   
    
    def __str__(self):
        return f"Vector({self.x}, {self.y}, {self.z})"
    
v1 = Vector(1, 2, 3)
v2 = Vector(4, 5, 6)
v3 = Vector(7, 8, 9)   

print(v1 + v2)
dot_product = v1 * v2   
print(f"Dot product of v1 and v2: {dot_product}")

print(v1 + v3)
print(f"Dot product of v1 and v3: {v1 * v3}")

'''

#7. Write __str__() method to print the vector as: 7i + 8j +10k .  Assume vector of dimension 3 for this problem.

'''

class Vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        result = Vector(self.x + other.x, self.y + other.y, self.z + other.z)
        return result

    def __mul__(self, other):
        result = self.x * other.x + self.y * other.y + self.z * other.z
        return result

    def __str__(self):
        return f"{self.x}i + {self.y}j + {self.z}k"

v1 = Vector(7, 8, 10)
print(v1)

'''


#8. Override the __len__() method on vector of problem 6 to display the dimension of the vector.

'''

class Vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        result = Vector(self.x + other.x, self.y + other.y, self.z + other.z)
        return result

    def __mul__(self, other):
        result = self.x * other.x + self.y * other.y + self.z * other.z
        return result

    def __str__(self):
        return f"{self.x},{self.y},{self.z}"

    def __len__(self):
        return 3  # Since it's a 3D vector
    
v1 = Vector(7, 8, 10)
print(f"Dimension of the vector: {len(v1)}")

'''

#Another solution is:

'''

class Vector:
    def __init__(self , l):
        self.l = l

    def __len__(self):
        return len(self.l)

v1 = Vector([7, 8, 10])
print(f"Dimension of the vector: {len(v1)}")

'''