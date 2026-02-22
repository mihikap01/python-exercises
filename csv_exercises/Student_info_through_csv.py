import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "students.csv", 'r') as csv_file:
  csv_reader = csv.reader(csv_file)
  math_score=[]

  for row in csv_reader:
    math_score.append(row[2])
    print(row[2])
