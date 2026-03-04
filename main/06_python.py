# 5.] Write a python program to print the following pattern :
# 5 
# 4 5
# 3 4 5
# 2 3 4 5
# 1 2 3 4 5

a=1
for i in range(5,0,-1):
    for j in range(i,6):
     print(j, end = ' ')
    print()