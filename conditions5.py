#Compute the income tax to be paid based on the salary entered.

s = int(input('Enter your salary in rupees.'))
t = 0

if s <= 100000:
    t = t  
elif s > 100000 and s <= 150000:
    t = (s - 100000) * 0.1
elif s > 150000 and s <= 250000:
    t = 5000 + (s - 150000) * 0.2
else:
    t = 25000 + (s - 250000) * 0.3

print('Income tax to be paid =', t)
