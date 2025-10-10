#recursion 
#base condition => used conditon when they stop.

# count=0
# def example():
#     global count
#     if count >=3:
#         return
    
#     count += 1
#     print(count)
#     print("Ramanji")
#     example()
# example()

# def sample_function(n):
#     if n <=1:
#         return
#     print(n)
#     print(n)
#     sample_function(n-1)
#     print(n)

# sample_function(10)

# def fact(n):
#     if n == 0:
#         return 1
#     if n == 1:
#         return 1
#     return n * fact(n-1)
# print(fact(5))

# Print first n natural numbers using recursion.
# def natural_numbers(n):
#     if n > 0:
#         natural_numbers(n-1) 
#         print(n)
# natural_numbers(10)

# N natural numbers using recursion in reverse order
# def natural_numbers_reverse(n):
#     if n > 0:
#         print(n)
#         natural_numbers_reverse(n-1) 
# natural_numbers_reverse(10)

# First n even numbers using recursion
# def natural_numbers(n):
#     if n > 0:
#         natural_numbers(n-1)
#         if n%2 == 0: 
#             print(n)
# natural_numbers(10)

#Sum of digits
1234
#4 + sum of digits(123)
#3 + sum of digits(12)
#2 + sum of digits(1)
#1 + sum of digits(0)
# num1=12345
# def sum_of_digits(num1):
    
#     if num1 < 10:
#         return num1
#     return num1 % 10 + sum_of_digits(num1 // 10)
# print(sum_of_digits(num1))

#reverse a string
# string1="bad moring"
# def reverse_string(string1):
    
#     if len(string1) == 0:
#         return ""
#     return reverse_string(string1[1:]) + string1[0]
# print(reverse_string(string1))

#multiplication

# def mul1(m,n):
#     if n == 1:
#         return m
#     if n == 0:
#         return 0
#     return m + mul1(m,n-1)
# print(mul1(5,7))

# Print list in a reverse order using Recursion 

def list_rev(list1):
    if len(list1) <= 1:
        return list1
    return [list1[-1]] + list_rev(list1[:-1])
list1=[1,2,3,4,5,6]
print(list_rev(list1))
# print exponent of two numbers without using (" * *") implement in Recursion
def power(base, exp):
    
    if exp == 0:
        return 1            
    if exp == 1:
        return base         
    
    
    return base * power(base, exp - 1)


print(power(2, 5))   

#fibbnoic
def fib(n):
    if n == 0 or n == 1:
        return n
    return fib(n-1) + fib(n-2)
print(fib(5))

#palindrome
str1="malayalam"
def palindrome(str1):
    if len(str1) <= 1:
        return True
    return (str1[0] == str1[-1]) and palindrome(str1[1:-1])
print(palindrome(str1))

