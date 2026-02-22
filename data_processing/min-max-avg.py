with open("data", "r") as f:
    read = f.read()
    cities = read.split('\n')
    min = float("inf")
    max = float("-inf")
    sum = 0
    divisor = 0
    for city in cities:
        if not city:
            continue
        list = city.split(';')
        numbers = float(list[1])

        if numbers < min:
            min = numbers
        if numbers > max:
            max = numbers
        sum = sum + numbers
        divisor = divisor + 1

    print(sum/divisor)
    print(min)
    print(max)



