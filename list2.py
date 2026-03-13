#sum of elements of a list

L = []
n = int(input('Enter no. of elements.'))
for i in range (n):
    num = int(input('Enter a value.'))
    L.append(num)
sum = 0
for i in range(len(L)):
    sum = sum + L[i]
print("Sum =", sum)
