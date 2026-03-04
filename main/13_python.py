# 12.] Write a python program to print the following pattern :
# E D C B A
# D C B A
# C B A
# B A
# A
a = 64
for i in range(5,0,-1):
    for j in range(i,0,-1):
        print(chr(64+j), end = ' ')
    print()
    
# a = 65
# for i in range(5):
#     for j in range(4-i,-1,-1):
#         print(chr(65+j), end = ' ')
#     print()