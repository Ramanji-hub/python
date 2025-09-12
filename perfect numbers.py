# # #perfect number
# # #6=> 1,2,3=>6

# # #check if the given number is a perfect number 
# # #check all the perfect numbers in the given range.

# # num = 28
# # sum_divisors = 0

# # for i in range(1, num):
# #     if num % i == 0:
# #         sum_divisors += i

# # if sum_divisors == num:
# #     print(f"{num} is a perfect number")
# # else:
# #     print(f"{num} is not a perfect number")


# # num = 28
# # sum_divisors = sum([i for i in range(1, num) if num % i == 0])

# # if sum_divisors == num:
# #     print(f"{num} is a perfect number")
# # else:
# #     print(f"{num} is not a perfect number")


# # def is_perfect(n):
# #     return sum(i for i in range(1, n) if n % i == 0) == n

# # num = 28
# # if is_perfect(num):
# #     print(f"{num} is a perfect number")
# # else:
# #     print(f"{num} is not a perfect number")


# # def perfect_numbers(limit):
# #     for num in range(1, limit + 1):
# #         if sum(i for i in range(1, num) if num % i == 0) == num:
# #             print(num, "is a perfect number")

# # perfect_numbers(1000)



# # # print prime digits
# # #2459
# # num=[2,4,5,9]
# # prime_digit=[2,3,5,7,9]
# # for digit in num:
# #     if digit in prime_digit:
# #         print(digit)



# # list1=[[1,2,3],[-5,6,7,8],[10,12,8]]
# # total_sum=0
# # for sublist in list1:
# #     for item in sublist:
# #         total_sum+=item
# # print(total_sum)


# #reverse a string
# # str="ramanji"
# # print(str[::-1])

# # str="ramanji"
# # for i in range(len(str)-1,-1,-1):
# #     print(str[i], end="")

# # str="ramanji htytui"
# # rev=""
# # for i in str:
# #     rev = i + rev
# # print(rev)

# # my_list = [1, 2, 3, 4, 5]
# # reversed_list = []

# # for i in range(len(my_list)-1, -1, -1):
# #     reversed_list.append(my_list[i])

# # print(reversed_list)


numbers = [1, 2, 3,"hello", 4, 5]
rev = []

for i in numbers:
    rev = [i] + rev  # prepend each number
    
print(rev)

# num=int(input("Enter the number:"))
# sum_divisior=0
# for i in range(1,num):
#     if num%i==0:
#         sum_divisior+=i
# if sum_divisior==num:
#     print(num)
# else:
#     print("non")

# for num in range(1,10000):
#     sum=0
#     for i in range(1, num):
#         if num%i==0:
#             sum+=1
#     if sum==num:
#         print(sum)

# largest of number in a list:

# numbers=[10,20,40,56,89]
# for i in numbers:
#     if [i]>numbers:
#         largest=i
# print(largest)

#lowest of numbers in a list
# numbers=[10,20,40,56,89]
# largest=numbers[0]
# smallest=numbers[0]
# for i in numbers:
    
#         if [i]>numbers:
#             largest=i
#         if [i]<numbers:
#             smallest=i
# print(largest)
# print(smallest)
    