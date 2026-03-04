
# 11.] Write a python program to print the following pattern :
# E D C B A
# E D C B
# E D C
# E D
# E
a = 65
for i in range(5):
    for j in range(4,i-1,-1):
        print(chr(65+j), end =' ')
    print()