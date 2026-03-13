#check if given value is a Disarium number.

n = int(input('Enter a value.'))

sum = 0
i = n
j = 0
while (i > 0):
    i = i // 10
    j = j + 1

k = n
while (k > 0):
    r = k % 10
    sum = sum + r ** j
    j = j - 1
    k = k // 10

if (n == sum):
    print (n, 'is a Disarium number.')
else:
    print (n, 'is NOT a Disarium number.')
