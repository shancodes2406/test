# marks = ((45, 45, 40), (35, 40, 38), (36, 30, 38), (25, 27, 20), (10, 15, 20))

T = ()
n = int(input('Enter the no. of students. '))

for i in range(n):
    print('STUDENT')
    M1 = int(input("Marks in subject 1: "))
    M2 = int(input("Marks in subject 2: "))
    M3 = int(input("Marks in subject 3: "))
    
    M = (M1, M2, M3)
    T = T + (M,)
print("Marks:", T)
