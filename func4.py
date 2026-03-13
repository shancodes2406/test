#area and circumference of a circle

def circle(r):
    a = (22/7)*r*r
    c = 2*(22/7)*r
    print('area =', a)
    print('circumference =', c)
radius = float(input('Enter radius of the circle. '))
circle(radius)
