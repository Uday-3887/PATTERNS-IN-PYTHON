
# 9.] Write a python program to print the following pattern :
# A B C D E
# A B C D
# A B C
# A B
# A
a=5
for i in range(a,0,-1):
    for j in range(i):
        print(chr(65+j),end=' ')
    print()