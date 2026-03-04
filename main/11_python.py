# 10.] Write a python program to print the following pattern :
# A B C D E
# B C D E
# C D E
# D E
# E

a = 65
for i in range(5):
    for j in range(i,5):
        print(chr(65+j), end = ' ')
    print()