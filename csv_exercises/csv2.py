from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

high_math = 0
name = ""
fp = open(BASE_DIR / "students.csv", "r")
for i in fp:
    #print(i)
    x = i.split(',')
    #print(x)
    print(x[0], x[1], x[2])
    if x[0] != 'StudentID':
        if int(x[2]) > int(high_math):
            high_math = x[2]
            name = x[1]
print('Highest scorer in Math:',name,',', high_math)













#hm = 0
#fp = open("students.csv", "r")
#for i in fp:
    #print("i", i)
    #x = i.split(',')
    #print("x", x)
    #print(x[1], x[2])
    #if int(i) > 0:
        #print("Title")





    #if i == 'Maths':
        #print('Title')
    #elif int(x[2]) > hm:
            #hm = x[2]
#print(hm)



    #highest_math = max(x[2])
    #print(highest_math)