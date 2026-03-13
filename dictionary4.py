#marks

D = {}

n1 = input('Enter name. ')
n2 = input('Enter name. ')
n3 = input('Enter name. ')

d1 = {}
d1[1] = 40
d1[2] = 70
d1[3] = 70
D[n1] = d1

print('Name')
print(n1)
print('Subject (key)\tMarks (value)')
for s in range(3):
    s = s + 1
    print(s, '\t\t', d1[s])
print()

d2 = {}
d2[1] = 40
d2[2] = 50
d2[3] = 60
D[n2] = d2

print('Name')
print(n2)
print('Subject (key)\tMarks (value)')
for s in range(3):
    s = s + 1
    print(s, '\t\t', d2[s])
print()

d3 = {}
d3[1] = 70
d3[2] = 80
d3[3] = 90
D[n3] = d3

print('Name')
print(n3)
print('Subject (key)\tMarks (value)')
for s in range(3):
    s = s + 1
    print(s, '\t\t', d3[s])
