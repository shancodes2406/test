#volume of cube, sphere, cuboid

print('\n Press 1 to calculate volume of cube')
print('\n Press 2 to calculate volume of sphere')
print('\n Press 3 to calculate volume of cuboid')
n = int(input('\n Make your choice'))

if n == 1:
    s = int(input('\n Enter side of cube.'))
    vol = s ** 3
    print ('volume of CUBE = ', vol)

elif n == 2:
    r = int(input('\n Enter radius of sphere.'))
    vol = (4/3)*3.14*r**3
    print ('volume of SPHERE = ', vol)

elif n == 3:
    l = int(input('\n Enter length of cuboid.'))
    b = int(input('\n Enter breadth of cuboid.'))
    h = int(input('\n Enter height of cuboid.'))
    vol = l * b * h
    print ('volume of CUBOID = ', vol)

else:
  print('Error')
