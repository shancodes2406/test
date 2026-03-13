a = int(input("Enter a number. "))
b = int(input("Enter a number. "))

def digit(a, b):
    if a%10 < b%10:
        return a
    else:
        return b

x = digit(a, b)
print("Number with minimum one's digit =", x)
