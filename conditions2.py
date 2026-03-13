#Comparison of 3 numbers.

a=int(input("Enter the value of the first number 'a'."))
b=int(input("Enter the value of the second number 'b'."))
c=int(input("Enter the value of the third number 'c'."))

if a>b and b>c:
    print ('a>b>c')
elif a>c and c>b:
    print ('a>c>b')
elif b>a and a>c:
    print ('b>a>c')
elif b>c and c>a:
    print ('b>c>a')
elif c>a and a>b:
    print ('c>a>b')
else:
    print ('c>b>a')
