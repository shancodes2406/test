#name & age

S = {}
x = int(input('Enter no. of values. '))
        
for i in range(x):
  n = input("Enter name: ")
  a = int(input("Enter age: "))
  S[n] = a

print ('Names w/ ages:', S)

for n, a in S.items():
    print (n, ':', a)
