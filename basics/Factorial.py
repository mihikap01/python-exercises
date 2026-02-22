# Calculate the factorial of a number

num = int(input("Enter a number: "))
x = 1
y = num
while x < int(num):
    y = x*y
    x = x+1

print(y)

