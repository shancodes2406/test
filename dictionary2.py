#search for name and recieve phone number

S = {}
x = 5
        
for i in range(x):
  n = input(f"Enter name #{i+1}: ")
  p = int(input("Enter phone number: "))
  S[n] = p

y = input("Enter a name to search. ")
if y in S:
    print("Name: ", {y}, ", phone number: ", {S[y]})
else:
    print ("Error! Match not found.")
