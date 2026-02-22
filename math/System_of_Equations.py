# This program solves a system of equations
from sympy import symbols, Eq, solve

x = 'x'
y = 0
print("This program solves a system  of equations.")
a = int(input("The first equation is represented by ax + by = c.\n Enter the value of a: "))
b = int(input("Enter the value of b: "))
c = int(input("Enter the value of c: "))
d = int(input("The second equation is represented by dx + ey = f.\n Enter the value of d: "))
e = int(input("Enter the value of e: "))
f = int(input('Enter the value of f: '))

y =(c - a*x)/b
print(y)


