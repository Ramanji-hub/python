# 1.WAP take a list add the that number
# total=0
# list1=[1,2,3,4,5,100]
# for i in list1:
#     total += i
# print(total)

# 2.WAP take a list find even number
# list1=[1,2,3,4,5,57,66,234]
# for i in list1:
#     if i%2==0:
#         print(i)

# 3. WAP PRINT COUNT THE EVEN ODD NUMBERS 1 TO 10
# even_count=0
# odd_count=0

# for i in range(76, 99):
#     if i%2==0:
#         even_count +=1
#     else:
#         odd_count +=1
# print(even_count)
# print(odd_count)

# 4.SUM OF DIGITS OF A NUMBER EXAMPLE 12322 OUTPUT=10
# sum=0
# num=235678
# for i in str(num):
#     sum += int(i)
# print(sum)

# PRODUCT OF DIGITS OF A NUMBER EXAMPLE 123 OUTPUT=6

# mul=1
# num=235678
# for i in str(num):
#     mul *= int(i)
# print(mul)

#Write a Python program using a for loop to print the numbers from 1 to 5.
# for i in range(1, 6):
#     print(i)

#Write a Python program using a for loop to print the even numbers from 2 to 10.
# for i in range(2,11,2):
#     print(i)

# n=0
# for i in range(1, 11):
#     n+=i
# print(n)

#Write a program to find the product of digits of a number
# num=123
# product=1
# for) digit in str(num):
#     product *= int(digit)
# print(product

#Write a Python program to print the reverse of numbers from 10 to 1 using a for loop.
# for i in range(10,0,-1):
#     print(i)

#Write a Python program using a for loop to print all the odd numbers between 1 and 20.
# for i in range(1,20,2):
#     print(i)

#Write a Python program to count how many even numbers are there from 1 to 50 using a for loop.
# count=0
# for i in range(1,50):
#     if i%2==0:
#         count += 1
# print(count)

#Write a Python program using a for loop to print the square of numbers from 1 to 10.

# for i in range(1,11):
#     print(i**2)

#Write a program using a for loop to print the sum of all even numbers from 1 to 100.
# sum=0
# for i in range(1,101):
#     if i%2==0:
#         sum += i
# print(sum)
# n=5
# for i in range(1, n+1):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# ch=input("Enter the single Character:").lower()
# if len(ch)>1 or len(ch)==0:
#     print("Inavalid input")
# else:
#     if ch in "aeiouAEIOU":
#         print("vowels")
#     #elif ch in "BCDFGHJKLMNPQRSTVWXYZbcdfghjklmnpqrstvwxyz":
#     elif ch.isalpha():
#         print("consonts")
    
#     else:
#         print("Sepcial charcters")


#fibnocci numbers
#0112358
n=10
num1=0
num2=1
for i in range(0,n):
    new_num=num1+num2
    num1=num2
    num2=new_num
print(num1)
