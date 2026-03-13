#frequency of words in a sentence

D = {}
s = input('Enter a sentence. ')

w = s.split()

for x in w:
    D[x] = w.count(x)

print(D)
