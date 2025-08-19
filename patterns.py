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





