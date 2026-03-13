# armstrong numbers below 1000

for n in range(1,1001):
    sum = 0
    i = n
    while i > 0:
        r = i % 10
        sum = sum + r ** 3
        i = i // 10
    if sum == n:
        print(n)
