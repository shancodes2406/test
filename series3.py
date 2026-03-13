"""
series where if n = odd
sum = 1/1 - 1/2 + ... + 1/n

if n = even
sum = 1/1 - 1/2 + ... - 1/n
"""

n = int(input('Enter a value.'))

f = 1
s = 0
for i in range (1, n+1):
    f = f * i
    if (i%2 == 0):
        s = s - i/f
    else:
        s = s + i/f

print (s)
