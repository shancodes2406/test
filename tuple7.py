#means

T1 = ()
T2 = ()
T3 = ()

n = int(input('Enter the no. of elements in T1. '))
m = int(input('Enter the no. of elements in T2. '))
l = int(input('Enter the no. of elements in T3. '))

a = 0
print('Tupple #1')
for i in range(n):
    x = float(input('Enter value: '))
    T1 = T1 + (x,)
    a = a + x
a = a/n
    
b = 0
print('Tupple #2')
for i in range(m):
    y = float(input('Enter value: '))
    T2 = T2 + (y,)
    b = b + y
b = b/m

c = 0
print('Tupple #3')
for i in range(l):
    z = float(input('Enter value: '))
    T3 = T3 + (z,)
    c = c + z
c = c/l

M = (a + b + c)/3

print("Mean element 1: ", a)
print("Mean element 2: ", b)
print("Mean element 3: ", c)

print ("Means of means: ", M)
