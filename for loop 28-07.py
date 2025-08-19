#Print numbers from 1 to 10.
# for i in range(1,11):
#     print(i,end=",")

#Print even numbers from 1 to 50.  
# for i in range(1,51):
#     if i%2==0:
#         print(i, end=',')  

#Print the sum of first 100 natural numbers.
# sum=0
# for i in range(1,101):
    
#     sum+=i
# print(sum)

#Print the multiplication table of a number (e.g., 5).
# n=int(input("Enter the number:"))
# for i in range(11,0,-1):
#     print(n,"X",i,"=",n*i)

#Print the square of numbers from 1 to 10.
# for i in range(1,11):
#     print(i**2, end=",")

#Print numbers in reverse from 20 to 1.
#n=int(input("Enter the number"))
# for n in range(20,0,-1):
#     print(n, end=",")

#Count the number of vowels in a string.
# count=0
# str="VenkAta RamanjI"
# for char in str:
#     if char in "aeiouAEIOU":
#         print(char, end=",")
#         count+=1
# print(count)

#lower case and uppercase
# str="Venkat Ramanji"
# # print("Character | case")
# # print("________|________")
# for char in str:
#     if char.isalpha():
#         if char.isupper():
#             case="upper"
#         else:
#             case="lower"
#         print("  " ,char,  "    |" ,  case)

#Print all characters of a string one by one.
# str="Venkat Ramanji"
# for char in str:
#     print(char,end=",")

#Calculate the factorial of a number (e.g., 5! = 120).
# num=10
# fact=1
# for i in range(1, num+1):
#     fact=fact*num
#     num=num-1
# print(fact)

#Check whether a number is prime or not.
# num=int(input("Enter the number:"))
# if num<=1:
#     print("Not a prime", num)
# else:
#     is_prime=True
#     for i in range(2, num):
#         if i%2==0:
#             is_prime=False
#         break
#     if is_prime:
#         print("Number is prime")
#     else:
#         print("Not prime")

# *
# * *
# * * *
# * * * *
# n=5
# for i in range(n):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# n=5
# for i in range(n):
#     print("*"*i)

# 1
# 1 2
# 1 2 3
# 1 2 3 4

# n=5
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(j, end=" ")
#     print()


# n=5
# for i in range(1,n+1):
#     for j in range(i):
#         print(i, end=" ")
#     print()

# A
# B B
# C C C
# D D D D

# n=5
# for i in range(n):
#     letter=chr(65+i)
#     for j in range(0,i+1):
#         print(letter,end=" ")
#     print()

# * * * *
# * * *
# * *
# *

# n=5
# for i in range(n):
#     for j in range(i,n-1):
#         print("*",end=" ")
#     print()

# 1
# 2 3
# 4 5 6
# 7 8 9 10

# n=4
# count=1
# for i in range(1,n+1):
#     for j in range(i):
#         print(count, end=" ")
#         count+=1
#     print()

#Check whether a number is a palindrome (e.g., 121, 1331)

# num=int(input("Enter the number:"))
# original=num
# reverse=0
# while num > 0:
#     digit=num%10
#     reverse=reverse*10+digit

#     num=num//10
# if original == reverse:
#     print("palandrome")
# else:
#     print("not a plandrome")

#Find the sum of digits of a number (e.g., 123 → 1+2+3=6).
# sum=0
# num=int(input("Enter the number:"))
# while num>0:
#     digit=num%10
#     sum+=digit
#     num=num//10
# print(sum)

#Find all the prime numbers between 1 and 100

# for num in range(1,100):
#     if num<=1:
#         continue
#     is_prime=True
#     for i in range(2,int (num**0.5) +1):
#         if num%i==0:
#             is_prime=False
#             break
#     if is_prime:
#         print(num, end=" , ")

#Print Fibonacci series up to n terms.
# n = int(input("Enter the number of terms: "))

# a, b = 0, 1  # First two terms of Fibonacci series

# if n <= 0:
#     print("Please enter a positive integer")
# elif n == 1:
#     print("Fibonacci series:", a)
# else:
#     print("Fibonacci series:", end=" ")
#     for i in range(n):
#         print(a, end=" ")
#         a, b = b, a + b  # Update values


#Check whether a number is an Armstrong number (e.g., 153 = 1³+5³+3³).

# num=int(input("Enter the number:"))
# n=len(str(num))
# total=0
# temp=num
# while temp>0:
#     digit=num%10
#     temp+=digit**n
#     num=num//10
# if total == num:
#     print("Armstrong number")
# else:
#     print("not armstrong number")

#Print all the factors of a number.

# num=int(input("Enter the number:"))
# i=1
# while i<=num:
#     if num%i==0:
#         print(i)
#     i+=1

#Find the greatest common divisor (GCD) of two numbers.
# gcd=1
# num1=int(input("Enter the number1:"))
# num2=int(input("Enter the number2:"))
# for i in range(1 ,(min(num1,num2))+ 1):
#     if num1%i==0 and num2%i==0:
#         gcd=i
#         print(i)
#Count the number of words in a sentence.
# count=0
# str1="Ramanji"
# for i in range(len(str1)):
#     count+=i
# print(i)

#Reverse a string using a for loop.
# string="ramanji"
# reverse=""
# for i in range(len(string)-1,-1,-1):
#     reverse+=string[i]
# print(reverse)

#Print ASCII value of each character in a string.

# for i in range(65,123):
#     if 65<=i<=90 or 97<=i<=122:
#         print(chr(i), end=" ")


# string="hello"
# reverse=""
# i=len(string)-1
# while i>=0:
#     reverse+=string[i]
#     i-=1
# print(reverse)







    
















