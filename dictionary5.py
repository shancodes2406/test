my_points = { 'a' : (4, 3), 'b' : (1, 2), 'c': (5, 1) }

z = 0
o = 0

for i in my_points:
    if my_points[i][0] > z:
        z = my_points[i][0]

    if my_points[i][1] > o:
        o = my_points[i][1]

print('Maximum value in 0th index: ', z)
print('Maximum value in 1st index: ', o)
