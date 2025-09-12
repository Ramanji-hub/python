# LOOPS
#Advantages of loops=> File size or space, Time efficeiency, Maintainability,
# Loops => for, While

# FOR LOOP

# iterable=> list,tuple, dictionary, set, string, range.
# for i in range(0,11):
#     print("Hi")
#     print("Hello")
#     print("This is me")
 

# for i in range(0,11):
#  if i%2==0:
#     print(i)

# for i in range(0,11,2):
#     print(i)

# for i in range(0,11):
#  if i%2!=0:
#     print(i)

# for i in range(0,11,3):
#     print(i)


# str1="ramanji"
# for i in str1:
#     print(i, end="   ")

# dict={"ramanji":1,'Venkat':2,"ram":3}
# for i in dict:
#     print(i, end=" ")

# set={"ramanji","sriny","venkat"}
# for i in set:
#     print(i, end=" ")

# count=0
# s="string"
# for i in s:
#     count+=1
# print(count)

# str1="ramanji"
# count=0
# for i in str1:
#     if i in "aeiouAEIOU":
#         count+=1
# print(count)
# odd_count=0
# even_count=0
# list1=[1,2,3,45,6,7]
# for i in list1:
#     if i%2==0:
#         even_count+=1
#     else:
#         odd_count+=1
# print(even_count)
# print(odd_count)

# s="N"
# for i in s:                                                     
#     if "A"<= i <="Z": 
        
#         print("Upper case")
#     else:
#         print("Lower cae")
    
    




# t=("ramanji","sriny","venkat")
# for i in t:
#     print(i, end=" ")
#     print(type(t))

# for i in range(1,100):
#     if(i >=40 and i <=49) or (i>=70 and i <=79):
#         print(i)

# for i in range(0,1000):
#     if(i>=500 and i<=599) or (i>=600 and i<=699):
#         print(i)
        

# n=int(input("Enter the number"))
# for i in range(1,21):
#     print(n,"*", i,"=",n*i)

# for i in range(1,1000):
#     print(f"{i}." ,end="")
# total=0
# for i in range(1,11):
#     total += i
#     print(i)
# print("total:",total) 

#While loop=> based on condition

# i=5
# while i<8:
#     print("Hello")
#     i+=1

#17 Table.
# n=17
# i=1
# while i<21:
#     print(n,"*",i,"=",n*i)
#     i=i+1

# Print all numbers from 1 to 100 using a for loop.
# for i in range(1, 101):
#     print(i)

#Write a program to print the sum of the first n natural numbers. (n*n+1/ 2)
# n=int(input("Enter the number"))
# sum=(n*n+1) //2
# print(sum)

#Print all even numbers between 1 and 50 using a while loop.
# n=1
# while n<=50:
#     if n%2==0:
#         print(n)
#     n=n+1

#Write a program to display the multiplication table of a given number. First 20
# n=20
# i=1
# while i<=10:
#     print(n,"X",i,"=",n*i)
#     i+=1

#Reverse a number using a while loop. 1. Also can we get the sum of all the digits.
# n=123
# sum1=0
# reverse=0
# while n>0:
#     digit=n%10
#     reverse=reverse*10+digit
#     sum1+=digit
#     n=n//10
# print("reverse the  number:",reverse)
# print("sum of the numbers:",sum1)


# Reverse the number:
# n=123
# reverse=0
# while n>0:
#     digit=n%10
#     reverse=reverse*10+digit
#     n=n//10
# print(reverse)


#Write a program to count the number of digits in a given number using a while loop
# count=0
# number=1223
# while number>0:
#    count+=1
#    +number=number//10
# print(count)


#Write a program that keeps asking the user to enter numbers until they enter a negative number. Use a while loop.
# while True:
#     n=int(input("Enter the number:"))
#     if n>=0:
#         print("This is positive number")
#     else:
#         print("Negative number")
#         break


#Print the first 10 terms of the Fibonacci series using a for loop.

# n=int(input("Enter the the terms:"))
# a,b=0,1
# #count=0
# while n>0:
#     print(a, end=" ")
    
#     next=a+b
#     a=b
#     b=next
#     n-=1
    #count+=1
#print(n)
    

# print(ord('b'))
# print(chr(98))

# n='A'
# for i in n:
#     if "A"<=i<="Z":
#         print("It is upper")
#     else:
#         print("it is lower case")

# n="r"
# for i in n:
#     if "A"<=i<="Z":
#         res=chr(ord(i)+32)
#         print(res)
#     else:
#         print("it is already in lower")


# n="M"
# for i in n:
#     if "A"<=i<="Z":
#         ch=chr(ord(i)+33)
#         print(ch)

# print(ord("J"))
# print(chr(74))

# count=0
# s="pYtHOn"
# for i in s:
#     if "a"<=i<="z":
#         count+=1
# print(count)

# count=0
# for i in s:
#     if "A"<=i<="Z":
#         count+=1
# print(count)
   

# m="pytO123n$@&?iKTE*"
# special=" "
# for i in m:
#     if not (("A"<=i<="Z") or ("a"<=i<="z") or ("0"<=i<="9")):
#         special+=i
# print(special)

# m="37fnf3$%^#@*kffkfl"
# special=""
# i=0
# while i<len(m):
#     ch=m[i]
#     if not (("A"<=ch<="Z") or ("a"<=ch<="z") or ("0"<=ch<="9")):
#         special+=ch
#     i+=1
# print(special)

# num=5
# fact=1
# while num>0:
#     fact=fact*num
#     num=num-1
# print(fact)

# num=5
# fact=1
# i=1
# while i<=num:
#     fact=fact*i
#     i+=1
# print(fact)


#Check if a given number is a prime number using a for loop

# num=int(input("Enter the number"))
# if num<=1:
#     print("number is Not prime")
# else:
#     is_prime=True
#     for i in range(2,num):
#         if num%i==0:
#             is_prime=False
#             break
#     if is_prime:
#         print("number is prime")
#     else:
#         print("Not prime")
#
#

# m="a3jkfnnk#$%^&@@jwfjkfb286"
# special=" "
# for i in m:
#     if not(("A"<=i<="Z") or("a"<=i<="z") or ("0"<=i<="9")):
#         special+=i
# print(special)

# num=5
# fact=1
# for num in range(1, 6):
#     fact=fact*num
#     num=num-1
# print(fact)

# i=65
# while i<=90 or i<=122:
#     print(chr(i), end=" "   )
#     i+=1
    

# i=97
# while i<=122:
#     print(chr(i), end=" ")
#     i+=1

# sum=0
# num=1234
# while num>0:
#     digit=num%10
#     sum+=digit
#     num=num//10
# print(sum)

# count=0
# str1="Ramanji"

# for i in str1:
   
#     count+=1
# print(count)

#Print the first 10 terms of the Fibonacci series using a for loop.

# a=0
# b=1
# num=10
# while num>0:
#     print(a, end=" ")
    
#     next=a+b
#     a=b
#     b=next
#     num-=1

#Write a program to calculate the factorial of a number using a while loop.
# fact=1
# num=5
# while num>0:
#     fact=fact*num
#     num=num-1
    
# print(fact)

#Print all numbers from 1 to 100 that are divisible by 3 and 5 using a for loop.
# for i in range(1, 101):
#     if i%3==0 and i%5==0:
#         print(i, end=" ")
    

# Implement a menu-driven program where the user can
# choose to:
# 1. Find the square of a number.
# 2. Find the cube of a number.
# 3. Exit.

# 1.Find the square of a number.

# while True:
#     print("\nMenu:")
#     print("1. Find the square of a number")
#     print("2. Find the cube of a number")
#     print("3. Exit")

#     choice = input("Enter your choice (1/2/3): ")

#     if choice == '1':
#         num = float(input("Enter a number: "))
#         print("Square of", num, "is", num ** 2)
#     elif choice == '2':
#         num = float(input("Enter a number: "))
#         print("Cube of", num, "is", num ** 3)
#     elif choice == '3':
#         print("Exiting the program. Goodbye!")
#         break
#     else:
#         print("Invalid choice. Please try again.")

#Implement a basic login system where the user has three attempts to enter the correct password using a loop.

# Set the correct password
# correct_password = "secret123"

# # # Maximum number of attempts
# max_attempts = 3

# # # Loop to give user 3 attempts
# for attempt in range(1, max_attempts + 1):
#     password = input("Enter your password: ")

#     if password == correct_password:
#         print("Login successful!")
#         break
#     else:
#         print(f"Incorrect password. Attempt {attempt} of {max_attempts}.")
        
#         if attempt == max_attempts:
#             print("Maximum attempts reached. Access denied.")

# for class_no in range(1,11):
    
#     for roll_no in range(1,31):
#         if roll_no % 2==0:
#             print("Class1",class_no, "roll no", roll_no)

# for class_no in range(1,11):
  
#         for roll_no in range(1,31):
#             if class_no % 3==0 and roll_no%7==0:
#                 print("Class1",class_no, "roll no", roll_no)


# num1=1
# while num1<=11:
#     for roll_no in range(1,31):
#           if num1 % 3==0 and roll_no%7==0:
#                 print("num1",num1, "roll no", roll_no)
#     num1+=1

          





#     
for j in range(1,13):
    for i in range(1,21):
        print(j,"X",i,"=",j*i)
    print()

    











