#average of marks

T = ()
S = ()
A = ()
n = int(input('Enter the no. of students. '))

for i in range(n):
    print('STUDENT')
    M1 = int(input("Marks in subject 1: "))
    M2 = int(input("Marks in subject 2: "))
    M3 = int(input("Marks in subject 3: "))
    
    M = (M1, M2, M3)
    T = T + (M,)

    Ms = M1 + M2 + M3
    S = S + (Ms,)

    Ma = Ms / 3
    A = A + (Ma,)
    
print("Marks:", T)
print("Sum:", S)
print("Average:", A)
