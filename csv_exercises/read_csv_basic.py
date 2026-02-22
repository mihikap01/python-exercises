from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

fp = open(BASE_DIR / "students.csv", "r")
header = next(fp)
math_scores = []
for line in fp:
    cols = line.strip().split(',')
    print(cols[1], "- Math:", cols[2])
    math_scores.append(int(cols[2]))
fp.close()

highest_math = max(math_scores)
print("Highest math score:", highest_math)
