#series where sum = 1/1! + 2/2! + 3/3! + ... + n/n!

n = int(input('Enter a value.'))

f = 1
s = 0
for i in range (1, n+1):
    f = f * i
    s = s + i/f

print (s)
