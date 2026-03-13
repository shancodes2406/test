"""
series where sin(x) = x - x^3/3! + x^5/5! - x^7/7! ....
convert x from degrees to radian
"""

n = int(input('Enter the no. of values.'))
a = int(input('Enter the angle in degrees.'))

x = a * 3.142 / 180

s = 0
for i in range (1, 2*n, 2):
    f = 1
    print (i)
    for j in range (1, i+1):
        f = f * j
    r = i - 1
    if (r%4 == 0):
        s = s + x**i/f
    else:
        s = s - x**i/f

print ("sin(x)", s)


