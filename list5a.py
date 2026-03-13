# abcde -> eabcd

L = []
n = 5
for i in range (n):
    num = int(input('Enter a value. '))
    L.append(num)
print('Original array: ', L)

temp = L[-1]
for i in range (n-1, 0, -1):
        L[i] = L[i-1]
print("Sorted array: ", L)
