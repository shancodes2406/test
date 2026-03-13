#Calculate the charge for a parcel taking weight of parcel as an input.

w = int(input('Enter the weight of your parcel.'))
c = 0

if w<=10:
    c = w*20  
elif w>10 and w<=30:
    c = 200 + (w-10)*10
elif w>30 and w<=50:
    c = 400 + (w-30)*8
else:
    c = 560 + (w-50)*5

print('The charge of the parcel =', c)
