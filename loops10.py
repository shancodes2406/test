# WHILE LOOP - generate the 1st 10 fibonacci series numbers (can be done with FOR loop too)

a = 0
b = 1
sum = 0

i = 1
while (i < 11):
    sum = a + b
    print (a)
    a = b
    b = sum
    i = i + 1
