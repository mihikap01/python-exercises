import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / 'students.csv', 'r') as file:
    reader = csv.reader(file)
    next(reader, None)
    data = []
    hm = 0
    for item in reader:
        data.append(item)
        if int(item[2]) > hm:
            hm = int(item[2])
print("Highest math score:", hm)

