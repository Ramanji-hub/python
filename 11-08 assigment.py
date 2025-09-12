# Palindromic Bus Ticket
# In a small town, bus tickets have a unique pattern — if the ticket number reads the same forwards and backwards, it is considered a “lucky” ticket.
# Given a ticket number as a string, write a program to:
# - Reverse the number
# - Check if it is a palindrome
# If it is, print "Lucky Ticket", otherwise print "Not Lucky".
# Input Format
# # A single line containing the ticket number as a string.
# # Output Format
# # Print "Lucky Ticket" if it is a palindrome, otherwise print "Not Lucky".
# # Constraints
# # 1 ≤ length of ticket number ≤ 10
# # Sample Test Cases
# # Input:
# # 121
# # Output:
# # Lucky Ticket
# # Input:
# # 123
# # Output:
# # # Not Lucky

# def ticket(num):
#     rev= " "
#     for ch in num:
#         rev= ch + rev
#     if num== num[::-1]:
#             print("lucky ticket")
#     else:
#             print("Not Lucky")
# user_num=input("Enter the ticket number")
# ticket(user_num)

# # A wizard is teaching you a math spell to calculate the *magic sum* of square numbers.
# # Given a number n, you must find the sum of the squares of all numbers from 1 to n.
# # For example, if n = 3, the result is 1² + 2² + 3² = 14.
# # Input Format
# # A single integer n.
# # Output Format
# # The sum of squares from 1 to n.
# # Constraints
# # 1 ≤ n ≤ 10^4
# # Sample Test Cases
# # Input:
# # 3
# # Output:
# # 14
# # Input:
# # 5
# # Output:
# #55

# # n=10
# # for i in range(1, n+1):
# #     square=i*i
#     print(square, end=",")

# def num(n):
#     for i in range(1, n+1):
#         square=i*i
#         print(square)
# input_num=int(input("Enter the number"))
# num(input_num)

# You are on a treasure island, and the treasure is buried at a specific location marked by a secret number between 1 and 100.
# Write a program that keeps asking the player to guess the number until they find it.
# After each wrong guess, display "Try Again!", and when they guess correctly, display "Treasure Found!".
# Input Format
# Multiple integer guesses entered one per line until the correct number is guessed.
# Output Format
# "Try Again!" for each wrong guess, and "Treasure Found!" when correct.
# Constraints
# Secret number is between 1 and 100.
# Sample Test Cases
# Input:
# 50
# 30
# 42
# Output:
# # Try Again!
# # Try Again!
# # Treasure Found!
# secret_number=42
# while True:
#     try:
#         guess = int(input("Enter the number"))
#     except ValueError:
#         print("Enter the valid number")
#         continue
    
#     if guess == secret_number:
#         print("Treasure found")
#         break
#     else:
#         print("try again")
# def num(n):
#     for i in range(1, n):
#         if i*i>n:
#             break
#         print(i*i)
# num(500)

# def cube(n):
#     for i in range(1,n+1):
#         print(i**3)
# n=int(input("Enter the number:"))
# cube(n)


