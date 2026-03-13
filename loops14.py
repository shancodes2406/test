# check if given number is a Krishnamurthy no. or not

n = int(input('Enter a value.'))
i = n
sum = 0
while (i > 0):
    r = i % 10
    f = 1
    for j in range (1, r + 1):
        f = f * j
    sum = sum + f
    i = i // 10

if sum == n:
    print (n, 'is a special number.')
else:
    print (n, 'is NOT a special number.')
