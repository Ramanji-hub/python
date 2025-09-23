# i == 0 top border
# j == 0 left border
# i = len(list1)-1 bottom border
# j = len(list1[i])-1 right border
# i == j -->diaognal left to right diagonal
# i+j = n - 1 or len(list1)-1 right to left diagonal
# if i >= j prints right angle triangle
#if i<= j print inverse right angle triangle


# #diagonal elements
# list1=[
#     [10,20,30],
#     [31,42,55],
#     [44,21,23]
# ]
# for i in range(len(list1)):
    
#     for j in range(len(list1[i])):
#         if i == j:
#             print(list1[i][j], end=" ")
#         else:
#             print("$", end=" ")
#     print()

# #sum of diagonals

# list1=[
#     [10,20,30],
#     [31,42,55],
#     [44,21,23]
# ]
# sum=0
# for i in range(len(list1)):
    
#     for j in range(len(list1[i])):
#         if i == j:
#             sum+=list1[i][j]
#             print(list1[i][j], end=" ")
#         else:
#             print("$", end=" ")
#     print()
# print(sum)

# #print 0th row
# list1=[
#     [10,20,30],
#     [31,42,55],
#     [44,21,23]
# ]
# sum=0
# for i in range(len(list1)):
    
#     for j in range(len(list1[i])):
#         if i == 0:
#             sum+=list1[i][j]
#             print(list1[i][j], end=" ")
#         else:
#             print("$", end=" ")
#     print()
# print(sum)

# #coloum of 2
# list1=[
#     [10,20,30],
#     [31,42,55],
#     [44,21,23]
# ]
# sum=0
# for i in range(len(list1)):
    
#     for j in range(len(list1[i])):
#         if j == 0:
#             sum+=list1[i][j]
#             print(list1[i][j], end=" ")
#         else:
#             print("$", end=" ")
#     print()
# print(sum)


# list1=[
#     [10,20,30,40,50],
#     [31,42,55,60,70],
#     [44,21,23,80,90]
# ]
# sum=0
# for i in range(len(list1)):
    
#     for j in range(len(list1[i])):
#         if j == 0 or i==0 or i == len(list1)-1 or j == len(list1[i])-1:
#             sum+=list1[i][j]
#             print(list1[i][j], end=" ")
#         else:
#             print("$ ", end=" ")
#     print()
# print(sum)

#along with boundary and diagonal
# list1=[
#     [10,20,30,40,50],
#     [31,42,55,60,70],
#     [44,21,23,80,90],
#     [31,34,56,88,90],
#     [22,45,65,78,29]
# ]
# sum=0
# for i in range(len(list1)):
    
#     for j in range(len(list1[i])):
#         if j == 0 or i==0 or i == len(list1)-1 or j == len(list1[i])-1 or i == j :
            
#                 sum+=list1[i][j]
#                 print(list1[i][j], end=" ")
#         else:
#             print("$ ", end=" ")
#     print()
# print(sum)

# #along with boundary and diagonal both sides
# list1=[
#     [10,20,30,40,50],
#     [31,42,55,60,70],
#     [44,21,23,80,90],
#     [31,34,56,88,90],
#     [22,45,65,78,29]
# ]
# sum=0
# for i in range(len(list1)):
    
#     for j in range(len(list1[i])):
#         if j == 0 or i==0 or i == len(list1)-1 or j == len(list1[i])-1 or i == j or i+j == len(list1)-1 :
            
#                 sum+=list1[i][j]
#                 print(list1[i][j], end=" ")
#         else:
#             print("$ ", end=" ")
#     print()
# print(sum)




    
