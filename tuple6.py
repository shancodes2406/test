# seq_a and seq_b

A = ()
B = ()
n = int(input("Enter no. of elements."))

count = 0
for i in range(n):
    x = int(input("Enter value for seq_A: "))
    A = A + (x,)

for i in range(n):
    y = int(input("Enter value for seq_B: "))
    B = B + (y,)

for i in range(n):
    if x == y:
        count = count + 1

if count == n:
    print(True)
else:
    print(False)
