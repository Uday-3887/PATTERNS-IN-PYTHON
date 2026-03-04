# # write a program to print following pattern:
# A 
# A  B
# A  B  C  D  
# A  B  C  D  E  
a = 65
for i in range(1,6):
    for j in range(a,i+a):
        print(chr(j), end = ' ')
    print()