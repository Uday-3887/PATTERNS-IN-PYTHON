
# 15.] Write a python program to print the following pattern :
# A B C D E
# F G H I
# J K L
# M N
# O
# # Method 1

# a = 65
# for i in range(1,6):        #coloumn
#     for j in range(5,i-1,-1):       #row
#         print(chr(a), end = ' ')
#         a+=1
#     print()
#     # Method 2
a = 65   
for i in range(5,0,-1):        #coloumn
    for j in range(i):       #row
        print(chr(a), end = ' ')
        a+=1
    print()