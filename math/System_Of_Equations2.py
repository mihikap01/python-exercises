# defining symbols used in equations
from sympy import symbols, Eq, solve

# or unknown variables
x, y, z = symbols('x,y,z')

# defining equations
eq1 = Eq((3*x + 2*y), 7)
print("Equation 1:")
print(eq1)

eq2 = Eq((5*x - 4*y), 2)
print("Equation 2")
print(eq2)

# solving the equation and printing the
# value of unknown variables
print("Values of 2 unknown variable are as follows:")
print(solve((eq1, eq2), (x, y)))