#selection-sort

L = []
n = int(input('Enter no. of elements.'))
for i in range (n):
    num = int(input('Enter a value. '))
    L.append(num)
print('Original array: ', L)

for i in range (n-1):
    for j in range (i+1, n):
        if L[j] < L[i]:
            L[i], L[j] = L[j], L[i]
print("Selection-sort array: ", L)
