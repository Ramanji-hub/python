# n=5
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j*i, end=",")
#     print()


# n=4
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j, end=" ")
    # print()

# Print a right-angled triangle of stars with n rows.

# *
# **
# ***
# ****

# n=4
# for i in range(0,n):
#     for j in range(i):
#         print("*",end="")
#     print("*")

# Write a Python program to print an inverted right-angled triangle of stars for n=5.

# Example Output (n=5):

# *****
# ****
# ***
# **
# *

# n=5
# for i in range(0,5):
#     for j in range(n-i):
#         print("*", end="")
#     print()

# Write a Python program to print the following pattern for n = 5:

#     *
#    **
#   ***
#  ****
# *****
# n=5
# for i in range(1,n+1):
#     print(" "*(n-i) + "*" * i)

# Write a Python program to print the following pyramid pattern for n = 5:

#     *
#    ***
#   *****
#  *******
# *********


# 👉 (Hint: Each row has spaces first, then stars.

# Row 1 → 4 spaces + 1 star

# Row 2 → 3 spaces + 3 stars

# Row 3 → 2 spaces + 5 stars

# Row 4 → 1 space + 7 stars

# Row 5 → 0 spaces + 9 stars)
# n=5
# for i in range(1, n+1):
#     #print spaces
#     for j in range(n-i):
#         print(" ", end="")
#     #print stars
#     for j in range(2*i-1):
#             print("*", end="")
#     print()

# Write a Python program to print the following inverted pyramid for n = 5:

# *********
#  *******
#   *****
#    ***
#     *
# n=5
# for i in range(1, n+1):
#     #print spaces
#     for j in range(i):
#         print(" ", end="")
#     #print stars
#     for j in range(2*(n-i)-1):
#             print("*", end="")
#     print()

# n=5
# for i in range(n):
#     print(" " * i + "*" * (2*(n-i)-1))

# Question 1: Diamond Pattern

# Print the following diamond for n = 5:

#     *
#    ***
#   *****
#  *******
# *********
#  *******
#   *****
#    ***
#     *

# n=5
# for i in range(1,n+1):
#     print(" "*(n-i) + "*" * (2*i-1))
# for i in range(n-1,0,-1):
#     print(" "*(n-i) + "*" * (2*i-1))
# print()


# Print a square of * with 4 rows and 4 columns.

# * * * *
# * * * *
# * * * *
# * * * *

# n=4
# for i in range(1, n+1):
#     for j in range(n):
#         print("*", end="")
#     print()


# Right Triangle

# Print a right-angled triangle of *.

# *
# * *
# * * *
# * * * *
# n=4
# for i in range(1,n+1):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# question 3: Inverted Right Triangle
# * * * *
# * * *
# * *
# *

# n=4
# for i in range(1,n+1):
#     for j in range(i,n+1):
#         print("*", end=" ")
#     print()

# Question 4: Number Triangle (Increasing)
# 1
# 1 2
# 1 2 3
# 1 2 3 4

# n=4
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j, end=" ")
#     print()

# Question 5: Number Triangle (Row Repeated)
# 1
# 2 2
# 3 3 3
# 4 4 4 4

# n=4
# for i in range(1, n+1):
#     for j in range(i):
#         print(i, end=" ")
#     print()

# Question 6: Alphabet Triangle
# A
# A B
# A B C
# A B C D


# n=4
# for i in range(1, n+1):
#     ch=65
#     for j in range(1,i+1):
#         print(chr(ch), end=" ")
#         ch+=1
#     print()

# Question 7: Inverted Alphabet Triangle
# A B C D
# A B C
# A B
# A

# n=4
# for i in range(1, n+1):
#     ch=65
#     for j in range(i,n+1):
#         print(chr(ch), end=" ")
#         ch+=1
#     print()


# question 8: Continuous Numbers
# 1
# 2 3
# 4 5 6
# 7 8 9 10

# num=1
# n=4
# for i in range(1, n+1):
#     for j in range(1,i+1):
#         print(num, end=' ')
#         num+=1
#     print()

#pattern of A
# n = 5
# for i in range(n):
#     for j in range(n):
#         if i == 0 or j == 0 or  i == n-3 or j == (n-1)-1 :
#             print('*', end=' ')
#         else:
#             print("  ",end=" ")
#     print()

#pattern of A
def pattern_A(n):
    for i in range(n):
        for j in range(n):
            if i == 0 or j == 0  or i==n-3  or j == (n-1)-1 :
                print('*', end=' ')
            else:
                print("  ",end=" ")
        print()
pattern_A(5)
