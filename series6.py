"""
series where cos(x) = 1 - x^2/2! + x^4/4! - x^6/6! ....
convert x from degrees to radian
"""

n = int(input('Enter the no. of values.'))
a = int(input('Enter the angle in degrees.'))

x = a * 3.142 / 180

s = 1
for i in range (2, 2*n + 1, 2):
    f = 1
    for j in range (2, i+1):
        f = f * j
    if (j%4 == 0):
        s = s + x**i/f
    else:
        s = s - x**i/f

print ("cos(x) =", s)
