D1 = { 'a' : 10, 'b' : 20, 'c' : 10 }
D2 = { 'a' : 10, 'b' : 20, 'c' : 30 }

c1 = 0
c2 = 0

V1 = list(D1.values())
V2 = list(D2.values())

for i in range(len(V1)):
    for j in range(i + 1, len(V1)):
        if V1[i] == V1[j]:
            c1 = c1 + 1

for i in range(len(V2)):
    for j in range(i + 1, len(V2)):
        if V2[i] == V2[j]:
            c2 = c2 + 1

if c1 > 0:
    print('D1: 2 keys have same values')
else:
    print('D1: No keys have same values')

if c2 > 0:
    print('D2: 2 keys have same values')
else:
    print('D2: No keys have same values')
    
