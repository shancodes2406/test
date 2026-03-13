#Comparison of 3 numbers (part 2)

a=int(input("Enter the value of the first number 'a'."))
b=int(input("Enter the value of the second number 'b'."))
c=int(input("Enter the value of the third number 'c'."))

if a>b:
    if a>c:
        if b>c:
            print ('a>b>c')
        else:
            print ('a>c>b')
    else:
        print ('c>a>b')
else:
    if a>c:
        print ('b>a>c')
    else:
        if b>c:
            print ('b>c>a')
        else:
            print ('c>b>a')
