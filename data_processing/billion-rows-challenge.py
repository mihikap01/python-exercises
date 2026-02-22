import string
import random



with open("data", "w") as f:
    for i in range(1_000_000_000):
        output = ""
        word = ""
        for i in range(random.randint(3, 6)):
            letter = random.choice(string.ascii_lowercase)
            word = word + letter
        output = f'{output}{word};{random.randint(-99, 99)}.{random.randint(0, 9)}\n'
        f.write(output)

