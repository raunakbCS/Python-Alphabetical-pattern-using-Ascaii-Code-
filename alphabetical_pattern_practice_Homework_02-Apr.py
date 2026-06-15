# Program to print the following pattern.

'''
 1.
 A->65
 A B->66
 A B C->67
 A B C D->68
 A B C D E->69
'''
'''
for i in range(65,70,+1):
    for j in range(65,i+1,+1):
        print(chr(j),end = " ")
    print()
'''

'''
 2.
 69<-E D C B A
 68<-D C B A
 67<-C B A
 66<-B A
 65<-A
'''
'''
for i in range(69,64,-1):
    for j in range(i,64,-1):
        print(chr(j),end = " ")
    print()
'''
'''
3.
A -> 65
B A -> 66
C B A -> 67
D C B A -> 68
E D C B A -> 69
'''
'''
for i in range(65,70,+1):
    for j in range(i,64,-1):
        print(chr(j),end = " ")
    print()
'''
'''
4.	
A B C D E -> 69
A B C D -> 68
A B C -> 67
A B -> 66
A -> 65
'''
'''
for i in range(69,64,-1):
    for j in range(65,i+1,+1):
        print(chr(j),end = " ")
    print()
'''
'''
5.	
a -> 97
b a -> 98
c b a -> 99
d c b a -> 100
e d c b a -> 101
'''
'''
for i in range(97,102,+1):
    for j in range(i,96,-1):
        print(chr(j),end = " ")
    print()
'''

'''
6.
a -> 97
b b -> 98
c c c -> 99
d d d d -> 100
e e e e e -> 101
'''
'''
for i in range(97,102,+1):
    for j in range(97,i+1,+1):
        print(chr(i),end = " ")
    print()
'''

'''

7.
A -> 65
B B -> 66
C C C -> 67
D D D D -> 68
E E E E E -> 69
'''
for i in range(65,70,+1):
    for j in range(65,i+1,+1):
        print(chr(i),end = " ")
    print()












