#non-void function

def add(a, b):
    s = a + b
    return s
x = int(input('Enter value for x. '))
y = int(input('Enter value for y. '))
r = add(x, y)
print('The sum =', r)
