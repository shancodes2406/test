#location of given element in list

L = []
for i in range (10):
    num = int(input('Enter a value.'))
    L.append(num)

x = int(input('Enter a number you want to search for in the list.'))

j = 0
for i in range (10):
    if (x == L[i]):
        print ('Location =', i)
        j = j + 1
if (j == 0):
    print ('This number is not present in the array.')
