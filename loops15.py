#check if given no. is niven no. or not

n = int(input('Enter a value.'))

sum = 0
i = n
while (i > 0):
    r = i % 10
    sum = sum + r
    i = i // 10

m = n % sum
if (m == 0):
    print (n, 'is a Harshad number.')
else:
    print (n, 'is NOT a Harshad number.')
