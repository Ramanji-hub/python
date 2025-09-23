# # Problem Solving

# # Edge Cases => it is a corner input.
# #Code Quality
# # Try to write every problem in a function.
# #Inbuilt methods => 
# # Interviews 
# # How to proceed with P . S questions in interviews.

# list1=[1,2,10,-11,32,62,90]
# def index_to_number(my_list):
#     return my_list[2]
# print(index_to_number(list1))


# def index_to_number(my_list):
#     try:
#         return my_list[2]
#     except IndexError:
#         return "Index out of range"

# print(index_to_number(list1))      # 10
# print(index_to_number([1]))        # Index out of range


# def index_to_number(my_list):
#     if len(my_list) > 2:
#         return my_list[2]
#     else:
#         return None   # or return "Not enough elements"

# print(index_to_number(list1))    # 10
# print(index_to_number([5]))      # None


# def index_to_number(my_list):
#     slice_result = my_list[2:3]  # gives [element] or []
#     return slice_result[0] if slice_result else None

# print(index_to_number(list1))    # 10
# print(index_to_number([7]))      # None


# def index_to_number(my_list):
#     for idx, val in enumerate(my_list):
#         if idx == 2:
#             return val
#     return None   # if not found

# print(index_to_number(list1))     # 10
# print(index_to_number([3]))       # None


#MAX    
#1.SORTING
#2.COMPARISION

# # list1=[-201,-202,-203,-204]
# # current_max=


# #how to reverse a list
# #list1.reverse()
# # list1=[10,20,30,40,50]
# #print(list1[: : -1])
# #print(list1)
# # list1=list1[: : -1]
# # print(list1)


# # for ind in range(0,len(list1)):
# #     print(ind)
# #     print(list1[ind])


# # new_list=[]
# # for i in list1:
# #     new_list.insert(0,i)
# # list1=new_list
# # print(list1)

# # for ind in range(len(list1)  -1, -1,-1):
# #     # print(ind)
# #     print(list1[ind])

# # # new_list=[]
# # # for ind in range(len(list1)  -1, -1,-1):
# # # #     # print(ind)
# # #     # print(list1[ind])
# # #     new_list.append(list1[ind])
# # # print(new_list)


# # # list1=[10,20,30,40,50]
# # # low=0
# # # high=len(list1) - 1
# # # while low < high:
# # #     list1[low], list1[high] = list1[high], list1[low]
# # #     low += 1
# # #     high -= 1
# # # print(list1)


# # #reverse a string.
# # #sum of digits =>[123,456,78,91,56]
# # list1=[123,456,78,91,56]
# # result=[]
# # for i in  list1:
# #     sum=0
# #     for j in str(i):
# #         sum+=int(j)
# #     result.append(sum)
# # print(result)


# # def sum_of_digits_in_list(numbers):
# #     result = []
# #     for num in numbers:
# #         digit_sum = 0
# #         while num > 0:       # math-only way (no string conversion)
# #             digit_sum += num % 10
# #             num //= 10
# #         result.append(digit_sum)
# #     return result


# # # Example usage
# # list1 = [123, 456, 78, 91, 56]
# # print(sum_of_digits_in_list(list1))

# # #output:[6,15,15,10,11]
# # #max digit in a number. #471
# # def max_num(number):
# #     for num in number:

# #sum of digits =>[123,456,78,91,56]
# #output:[3,6,8,9,6]

# #bubble sort

# list1=[10, -2, 45, 67, 81, 100, -200]
# # [-2, 10, 45, 67, 81, 100, -200]
# # [-2, 10, 45, 67, 81, -200, 100]
# # for i in range(0,6):
# #     for i in range(0,len(list1)):
# #         if list1[i] > list1[i+1]:
# #             list1[i] , list1[i+1] = list1[i+1], list1[i]
# #     print(list1)
    


# #liner search
# #O(n)=> linerar complicity

# # list1 = [10, -2, 45, 67, 81, 100, -200]
# # search_elem=200
# # flag=True
# # for i in range(0,len(list1)):
# #     if list1[i]==search_elem:
# #         print(i, "element Found")
# #         flag=False
# #         break
# # if flag==True:
# #     print("Not Found")



# # def linear_search(input_list,search_elem):
# #     for i in range(0,len(input_list)):
# #         if input_list[i]==search_elem:
# #             return i
# #     return "not found"



# #binary search=> but in the sorted list

# list1=[10,-2,45,67,81,100,-200]
# list1.sort()
# print(list1)

# low,high=0,len(list1)-1
# search_elem=-200
# flag=True
# while low<=high:
#     mid=(low+high)//2
#     if list1[mid] == search_elem:
#         print(list1[mid])
#         flag=False
#         break
       
#     elif list1[mid]>search_elem:
#         high=mid-1
#     else:
#         low = mid+1

# if flag==True:
#     print("not found")
# else:
#     print("found")


# #TIME COMPLEXCITY
# #linear time complexcity O(n)
# #method 1
# n=10
# sum=0
# for i in range(1, n+1): 
# #10 => 10 operations
# #100 => 100 operations

#     sum+=i
# print(sum)

# #constant time complexity  = O(1)
# #method2
# print(n*((n+1)//2)) #any number it has 3 operations
# #Time Complexcity

# #no.of operations ~~ Time
# #consatnt T.C (constant operations)

# #O(n square)
# m=10
# n=20
# for i in range(1,m+1):
#     for j in range(1, n+1):
#         print(i+j)

# #O(logn) C<logn<L


# 1. "Given a list where each element represents the color of a sock, e.g., ['red', 'green', 'red', 'purple', 'green', 'black', 'red'], how many days can I sustain if I can wear only one matching pair of socks per day and each pair can be used only once?"

# socks=["red","green","red","purple","green","black","red"]
# sock_count={}
# for color in socks:
#     if color in sock_count:
#         sock_count[color]+=1
#     else:
#         sock_count[color]=1
# total_pairs=0
# for color in sock_count:
#     pairs = sock_count[color]//2
#     total_pairs+=pairs

# print(total_pairs)
# # 2. Find the missing numbers. Input: 34571  	Output : 26 missing

# num=34571
# digits=[]
# while num > 0:
#     digit=num%10
#     digits.append(digit)
#     num=num//10
    
# min_digit=min(digits)
# max_digit=max(digits)

# missing_numbers=[]
# for i in range(min_digit, max_digit+1):
#     if i not in digits:
#         missing_numbers.append(i)
# print(sorted(digits))
# print(missing_numbers)   


# def find_missing_numbers(num):
#     digits = []  

    
#     while num > 0:
#         digit = num % 10
#         digits.append(digit)
#         num = num // 10

    
#     min_digit = min(digits)
#     max_digit = max(digits)

    
#     missing_numbers = []
#     for i in range(min_digit, max_digit + 1):
#         if i not in digits:
#             missing_numbers.append(i)

    
#     return sorted(digits), missing_numbers



# num = 34571 
# digits_present, missing = find_missing_numbers(num)
# print("Digits present:", digits_present)
# print("Missing numbers:", missing)


# # 3. Matrix addition using range.

# def add_matrix(matrix1, matrix2):
#     rows=len(matrix1)
#     cols=len(matrix1[0])
#     result=[]
#     for i in range(rows):
#         result_rows=[]
#         for j in range(cols):
#             result_rows.append(matrix1[i][j]+matrix2[i][j])
#         result.append(result_rows)
#     for rows in result:
#         print(rows)

# matrix1=[
#     [1,2,3],
#     [4,5,6]
# ]

# matrix2=[
#     [7,8,9],
#     [10,11,12]
# ]
# add_matrix(matrix1,matrix2)

# list1=[
#     [10,20,30],
#     [31,42,55],
#     [44,21,23]
# ]
# for i in range(len(list1)):
#     for j in range(len(list1[i])):
#         print(list1[i][j], end=" ")
#     print()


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




    
