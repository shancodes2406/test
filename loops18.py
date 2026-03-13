#check if given value is a Happy number

n = int(input('Enter a value.'))

i = n

if (i == 1 or i == 7):
    print (n, 'is a happy number.')
else:
    while (i >= 10):
        sum = 0
        while (i > 0):
            r = i % 10
            sum = sum + r ** 2
            i = i // 10
        i = sum
        print (sum)

        if (sum == 1):
            print (n, 'is a happy number.')
        else:
            print (n, 'is NOT a happy number.')
