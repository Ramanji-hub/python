# for i in range(3):
#     print("*")

# for i in range(5):
#     for j in range(5):
#         print("*",end=" ")
#     print()
# n=5
# for j in range(n):
#     for i in range(n):
#         if j == n//2:
#             print("*",end=" ")
#     print()

# * * * * *

# n=5
# for j in range(n):
#     for i in range(n):
#         if i == n//2:
#             print("*",end=" ")
#         else:
#             print("$",end=" ")
#     print()

# $ $ * $ $ 
# $ $ * $ $ 
# $ $ * $ $
# $ $ * $ $
# $ $ * $ $

# n=5
# for i in range(n):
#     for j in range(n):
#         if i>=j:
#                 print("*", end=" ")
#         else:
#                 print(" ", end=" ")

#     print()

# *
# * *       
# * * *
# * * * *
# * * * * *

# n=9
# for i in range(n):
#     for j in range(n):
#         if i<=j :
#                 print("*", end=" ")
#         else:
#                 print(" ", end=" ")

#     print()

# * * * * * 
#   * * * * 
#     * * *
#       * *
#         *

# n=5
# for i in range(n):
#     for j in range(n):
#         if i <= j or i+j == n-1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# * * * * * 
#   * * * * 
#     * * *
#   *   * *
# *       *


# n=7
# for i in range(n):
#     for j in range(n):
#         if i >= j or i+j==n-1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# *           * 
# * *       *
# * * *   *
# * * * *
# * * * * *
# * * * * * *
# * * * * * * *

# n=7
# for i in range(n):
#     for j in range(n):
#         if i+j<=n-1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# * * * * * * * 
# * * * * * *   
# * * * * *
# * * * *
# * * *
# * *
# *

# n=7
# for i in range(n):
#     for j in range(n):
#         if i+j<=n-1 or i==j:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# * * * * * * * 
# * * * * * *   
# * * * * *
# * * * *
# * * *   *
# * *       *
# *           *

# n=7
# for i in range(n):
#     for j in range(n):
#         if i+j>=n-1 or i==j:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# *           * 
#   *       * * 
#     *   * * *
#       * * * *
#     * * * * *
#   * * * * * *
# * * * * * * *

n=7
for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()