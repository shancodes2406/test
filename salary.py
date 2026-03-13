#basic salary, DA=50%, HRA=20%, TA=10%, PF=8.33%, gross=b+da+hra+ta, net=gross-pf

sal=int(input('Enter your basic salary.'))
DA=sal*0.5
HRA=sal*0.2
TA=sal*0.1
PF=sal*0.0833
gross=sal+DA+HRA+TA
net=gross-PF
print('Dearness allowance =', DA)
print('House rent allowance =', HRA)
print('Travel allowance =', TA)
print('Provident fund =', PF)
print('Gross salary =', gross)
print('Net salary =', net)
