#merge sort

L1 = []
n = 5
for i in range (n):
    num = int(input('Enter a value. '))
    L1.append(num)
print(L1)

L2 = []
for j in range (n):
    num = int(input('Enter a value. '))
    L2.append(num)
print(L2)

L3 = []
i = 0
j = 0
while (i<5) and (j<5):
    if (L1[i] < L2[j]):
        L3.append(L1[i])
        i=i+1
    else:
        L3.append(L2[j])
        j=j+1
while (i<5):
    L3.append(L1[i])
    i=i+1
while (j<5):
    L3.append(L2[j])
    j=j+1
print ('Merged array: ', L3)
