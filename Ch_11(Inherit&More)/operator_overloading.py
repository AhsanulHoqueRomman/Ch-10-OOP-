'''
Operator overloading means giving special meaning to an operator when it is used with objects of a class.

Normally operators like +, -, *, == work with numbers or strings.
With operator overloading, we can make these operators work with our own objects (classes).

Operators in Python can be overloaded using dunder methods.
These methods are called when a given operator is used on the objects.

Common Operator Overloading Methods:

Operator	 Method
+	        __add__()
-	        __sub__()
*	        __mul__()
/	        __truediv__()
==	        __eq__()
>	        __gt__()
<	        __lt__()
//          __floordiv__()
%	        __mod__()
**	        __pow__()
__str__()	 String representation of the object
__repr__()	 Official string representation of the object
__len__()	 Length of the object

In addition to these, there are many other dunder methods that can be overloaded to provide custom behavior for various operators.


Example of Operator Overloading:

'''

#Example of __add__ Operator Overloading:

'''
class Number:
    def __init__(self, num):
        self.num = num

    def __add__(self, other):
        return self.num + other.num
    
num1 = Number(5)
num2 = Number(10)

result = num1 + num2        # This will call the __add__ method
print(result)               # Output: 15

'''

#Another example of Operator Overloading:

'''

import math

class Vector:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Overloading +
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    # Overloading -
    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    # Overloading * (dot product)
    def __mul__(self, other):
        return self.x * other.x + self.y * other.y

    # Overloading ==
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    # Vector magnitude
    def magnitude(self):
        return math.sqrt(self.x**2 + self.y**2)

    # String representation
    def __str__(self):
        return f"Vector({self.x}, {self.y})"


v1 = Vector(3, 4)
v2 = Vector(1, 2)

# Using overloaded operators
print("Vector 1:", v1)
print("Vector 2:", v2)

print("Addition:", v1 + v2)
print("Subtraction:", v1 - v2)
print("Dot Product:", v1 * v2)

print("Magnitude of v1:", v1.magnitude())

print("Are vectors equal?", v1 == v2)

'''

#Another example of Operator Overloading :


class Matrix:

    def __init__(self, data):
        self.data = data   # 2D list

    # Pretty print
    def __str__(self):
        result = ""
        for row in self.data:
            result += str(row) + "\n"
        return result

    # Addition
    def __add__(self, other):
        result = []
        for i in range(len(self.data)):
            row = []
            for j in range(len(self.data[0])):
                row.append(self.data[i][j] + other.data[i][j])
            result.append(row)
        return Matrix(result)

    # Subtraction
    def __sub__(self, other):
        result = []
        for i in range(len(self.data)):
            row = []
            for j in range(len(self.data[0])):
                row.append(self.data[i][j] - other.data[i][j])
            result.append(row)
        return Matrix(result)

    # Multiplication (Matrix multiplication)
    def __mul__(self, other):
        result = []

        for i in range(len(self.data)):
            row = []
            for j in range(len(other.data[0])):
                sum = 0
                for k in range(len(other.data)):
                    sum += self.data[i][k] * other.data[k][j]
                row.append(sum)
            result.append(row)

        return Matrix(result)

    # Equality check
    def __eq__(self, other):
        return self.data == other.data


# Create matrices
m1 = Matrix([[1, 2], [3, 4]])
m2 = Matrix([[5, 6], [7, 8]])

# Operations
print("Matrix 1:\n", m1)
print("Matrix 2:\n", m2)

print("Addition:\n", m1 + m2)
print("Subtraction:\n", m1 - m2)
print("Multiplication:\n", m1 * m2)

print("Are equal?", m1 == m2)