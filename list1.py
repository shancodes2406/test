L = []
n = int(input('Enter no. of elements.'))
for i in range (n):
    num = int(input('Enter a value'))
    L.append(num)
print(L)
for i in range(len(L)-1, -1, -1):
    print(L[i], end=' ')
