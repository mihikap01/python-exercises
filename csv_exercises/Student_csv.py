import csv
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / 'students.csv', 'r') as file:

     csv_reader = csv.reader(file)
     df = pd.read_csv(BASE_DIR / 'students.csv')
     print(df)

     math_score = df[['StudentID','Maths']]
     print(df['Maths'][0])
     print(math_score)

     science_score = df['Science']
     #print(science_score)

     english_score = df['English']
     #print(english_score)

     highest_math = df['Maths'].max()
     print("Highest math score:", highest_math)











