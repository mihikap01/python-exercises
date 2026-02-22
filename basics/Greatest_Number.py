import math
y = -math.inf

n = int(input("Enter number of elements: "))
list = []

for i in range(n):
    x = int(input())
    list.append(x)

print("List:", list)

for i in list:
    if i > y:
        y = i
print("Greatest Number: ", y)
