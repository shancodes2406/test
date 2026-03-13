#tuple storing first 9 terms of fibonacci series

T = ()
n = 10

j = 0
k = 1
for i in range (1, n):
    T = T + (j,)
    l = j + k
    j = k
    k = l
print ('Combined tuple:', T)
