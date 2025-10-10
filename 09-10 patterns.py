
# n=5
# for i in range(n):
#     one_visited=False
#     start= i + 1
#     for sp in range(2*(n-i-1)):
#         print(" ",end="")
#     for j in range(2*i+1):
#         print(start,end=" ")
#         if start == 1:
#             one_visited=True
#         if one_visited == False:
#             start -= 1
#         else:
#             start+=1
#     print()

#         1 
#       2 1 2 
#     3 2 1 2 3
#   4 3 2 1 2 3 4
# 5 4 3 2 1 2 3 4 5

# start=65
# n=6
# for i in range(n):
    
#     for j in range(n):
#         print(chr(start),end=" ")
#         start+=1
#     print()

# A B C D E F 
# G H I J K L 
# M N O P Q R
# S T U V W X
# Y Z [ \ ] ^
# _ ` a b c d

#traingle  => right angle trainagle
#even rows => print numbers in ascending order
#odd rows => descending order
#Exclude prime numbers
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
n=5
start=1
for i in range(n):
    req_elements= i+1
    ele_list=[]
    while req_elements > 0:
        
        if is_prime(start):
            start += 1
            continue
        ele_list.append(start)
        req_elements -= 1
        start += 1
    if i % 2 == 0:
        print(ele_list)
        
    else:
        print(ele_list[: : -1])
