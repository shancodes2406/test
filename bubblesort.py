#bubble-sort

L = []
n = int(input('Enter no. of elements.'))
for i in range (n):
    num = int(input('Enter a value. '))
    L.append(num)
print('Original array: ', L)

for i in range (n-1):
    for j in range (n-i-1):
        if L[j] > L[j+1]:
            L[j], L[j+1] = L[j+1], L[j]
print("Bubble-sort array: ", L)
