#Switch-case

A = int(input('Enter the first number.'))
B = int(input('Enter the second number.'))

print('\n Press 1 for Addition (A + B)')
print('\n Press 2 for Subtraction (A - B)')
print('\n Press 3 for Multiplication (A / B)')
print('\n Press 4 for Division (A * B)')

n = int(input('\n Make your choice'))


if n == 1:
   sum = A + B
   print ('sum = ', sum)

elif n == 2:
  sub = A - B
  print ('difference = ', sub)

elif n == 3:
   mul = A * B
   print ('product = ', mul)

elif n == 4:
   div = A / B
   print ('ratio = ', div)

else:
  print('Error')
