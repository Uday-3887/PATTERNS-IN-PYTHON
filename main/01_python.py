# write a python program to read a number and add print a right 
# triangle using"*".
# *
# * *
# * * * 
# * * * * 
# * * * * * 

for i in range(1,6):
    for j in range(i):
     print('*', end = ' ')
     i+=2
    print()