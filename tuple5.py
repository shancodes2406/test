# (a,b) -> even

T = ()
n = int(input('Enter no. of pairs. '))

count = 0
for i in range(n):
    a = int(input("Enter first value. "))
    b = int(input("enter second value. "))
    
    M = (a, b)
    T = T + (M,)

    r = a%2
    q = b%2
    if (r == 0 and q == 0):
        count = count + 1
    
print("Tupple:", T)
print('No. of pairs with 2 even numbers =', count) 
