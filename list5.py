# abcde -> eabcd

L = []
n = 5
for i in range (n):
    num = int(input('Enter a value. '))
    L.append(num)
print('Original array: ', L)

for j in range (n-1):
    for i in range (n-1):
        x = i+1
        L[x], L[i] = L[i], L[x]
print("Sorted array: ", L)
