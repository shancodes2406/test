#check if given value is an armstrong number

n = int(input('Enter a value.'))

sum = 0
i = n
while (i > 0):
    r = i % 10
    sum = sum + r ** 3
    i = i // 10

print(sum)
if sum == n:
    print (n, 'is an Armstrong number.')
else:
    print (n, 'is NOT an Armstrong number.')
