# A pattern

for row in range(1, 8):
    for col in range(1, 8):
        if (row == 1 and col == 4) or \
           (row == 2 and (col == 3 or col == 5)) or \
           (row == 3 and (col == 2 or col == 6)) or \
           (row == 4) or \
           (row >= 5 and (col == 1 or col == 7)):
            print("*", end="")
        else:
            print(" ", end="")
    print()


# B pattern

for row in range(1,8):
    for col in range(1,5):
        if row==1 or row==4 or row==7 or col==1 or col==4:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

# C pattern

for row in range(1,5):
    for col in range(1,5):
        if row==1 or col==1 or row==4:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()   

# D pattern

for row in range(1,8):
    for col in range(1,8):
        if (row == 1 and col != 7) or \
   (row == 7 and col != 7) or \
   col == 1 or \
   (col == 7 and row != 1 and row != 7):
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print() 

# E pattern

for row in range (1,6):
    for col in range(1,6):
        if row==1 or col==1 or row==3 or row==5:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()  

# F pattern

for row in range(1,6):
    for col in range(1,6):
        if row==1 or col==1 or row==3:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()  

# G pattern

for row in range(1,6):
    for col in range(1,6):
        if row == 1 or row == 5 or col == 1 or \
           (row == 3 and col >= 3) or \
           (col == 5 and row >= 3):
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()  

# H pattern

for row in range(1,6):
    for col in range(1,6):
        if col==1 or col==5 or row==3:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()  

# I pattern 

for row in range(1,6):
    for col in range(1,6):
        if row==1 or row==5 or col==3:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()  

# J pattern
for row in range(1,6):
    for col in range(1,6):
        if row==1 or col==5 or row==5 or (row==4 and col==1):
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()   

# K pattern

for row in range(1,6):
    for col in range(1,6):
        if col == 1 or \
           (row == 1 and col == 5) or \
           (row == 2 and col == 4) or \
           (row == 3 and col == 3) or \
           (row == 4 and col == 4) or \
           (row == 5 and col == 5):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()    

# L pattern
for row in range(1,6):
    for col in range(1,6):
        if row==5 or col==1:
              print("*", end=" ")
        else:
            print(" ", end=" ")
    print()       

# M pattern
for row in range(1,6):
    for col in range(1,6):
        if col==1 or col==5 or (row == col and row <= 3) or (row+col==6 and row<=3):
              print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# N pattern
for row in range(1,6):
    for col in range(1,6):
        if col==1 or col==5 or row==col:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()     

# O pattern
for row in range(1,6):
    for col in range(1,6):
        if col==1 or col==5 or row==1 or row==5:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()      

# P pattern
for row in range(1,6):
    for col in range(1,6):
        if row==1 or col==1 or row==3 or(col==5 and row<=3):
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()          

# Q pattern
for row in range(1, 8):
    for col in range(1, 8):
        if (row == 1 and col != 1 and col != 7) or \
           (row == 7 and col != 1) or \
           (col == 1 and row != 1 and row != 7) or \
           (col == 7 and row != 1) or \
           (row == 5 and col == 4) or \
           (row == 6 and col == 6):
            print("*", end="")
        else:
            print(" ", end="")
    print()          

# R pattern
for row in range(1,8):
    for col in range(1,6):
        if row==1 or col==1 or row==4 or(col==5 and row<=3)or (row == 5 and col == 3)or  (row == 6 and col == 4) or (row == 7 and col == 5):
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print() 

# S pattern
for row in range(1,6):
    for col in range(1,6):
        if row==1 or (col==1 and row<=3) or row==5 or (col==5 and row>=3) or row==3:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()   

# T pattern
for row in range(1,6):
    for col in range(1,6):
        if row==1 or col==3:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print() 

# U pattern 
for row in range(1,6):
    for col in range(1,6):
        if row==5 or col==5 or col==1:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

# V pattern
for row in range(1, 8):
    for col in range(1, 8):
        if (row <= 2 and (col == 1 or col == 7)) or \
           (row >= 3 and row <= 4 and (col == 2 or col == 6)) or \
           (row >= 5 and row <= 6 and (col == 3 or col == 5)) or \
           (row == 7 and col == 4):
            print("*", end="")
        else:
            print(" ", end="")
    print()  

# W pattern
for row in range(1,8):
    for col in range(1,8):
        if col == 1 or col == 7 or \
   (row == 4 and col == 4) or \
   (row == 5 and (col == 3 or col == 5)) or \
   (row == 6 and (col == 2 or col == 6)):
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

# X pattern
for row in range(1,6):
    for col in range(1,6):
        if col==row or row+col==6:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()

# Y pattern
for row in range(1, 8):
    for col in range(1, 8):
        if (row == 1 and (col == 1 or col == 7)) or \
           (row == 2 and (col == 2 or col == 6)) or \
           (row == 3 and (col == 3 or col == 5)) or \
           (row >= 4 and col == 4):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

# Z pattern
for row in range(1,6):
    for col in range(1,6):
        if row==1 or row==5 or row+col==6:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()