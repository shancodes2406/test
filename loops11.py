# WHILE LOOP - generate fibonacci series numbers below 100

a = 0
b = 1
sum = 1
print ('0')
while (sum < 100):
    print (sum)
    sum = a + b
    a = b
    b = sum
