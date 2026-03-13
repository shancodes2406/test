n = int(input("Enter a number. "))

import random
min = 10**(n-1)
max = 10**n

print(random.randint(min, max))

