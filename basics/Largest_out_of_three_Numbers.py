# this program finds the largest of 3 numbers

import math
x = -math.inf
a, b, c = input("Enter three numbers ( ex: 1, 2, 3) : ").split()
lst = [a, b, c]
for i in lst:
    if i > str(x):
        x = i
print(x)



