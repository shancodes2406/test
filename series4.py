# series where sum = 1+2/2*3 + 2+3/3*4 + ... + [n+(n+1)]/[(n+1)*(n+2)]

n = int(input('Enter a value.'))

s = 0
for i in range(1, n+1):
    j = i+(i+1)
    k = (i+1)*(i+2)
    s = s + j/k

print (s)
