# Find the sum of elements in a given list
choice = input("Is it a list a of integers or strings (enter I or S): ")
if choice == "I":
    y = 0
    n = int(input("Enter number of elements: "))
    list = []

    for i in range (n):
        x = int(input())
        list.append(x)

    print("List:", list)

    for i in list:
        y = y + i
    print(y)

else:
    y = ''
    n = int(input("Enter number of elements: "))
    list = []

    for i in range(n):
        x = input()
        list.append(x)

    print("List:", list)

    for i in list:
        y = str(y) + i
    print(y)