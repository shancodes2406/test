#max and min values in a list

L = []
for i in range (10):
    num = int(input('Enter a value.'))
    L.append(num)

max = L[0]
min = L[0]
for i in range (10):
    if L[i] > max:
        max = L[i]
    if L[i] < min:
        min = L[i]

print ('Maximum value =', max)
print ('Minimum value =', min)
