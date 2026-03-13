#factorial of a number

def factorial(n):
    f = 1
    for i in range(1, n + 1):
        f = f * i
    return f
x = int(input('Enter the no. to find its factorial.'))
r = factorial(x)
print('Factorial =', r)
