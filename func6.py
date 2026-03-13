#usd to inr - non-void

def money(usd):
    inr = usd*91.6755
    return inr
dollar = float(input('Enter amount in dollars. '))
rupee = money(dollar)
print('amount in rupees =', rupee)
