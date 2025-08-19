#Write a Python program to check whether a number entered by the user is positive, negative, or zero.
# num=int(input("Enter a number:"))
# if num>0:
#     print("positive")
# elif num>=0 or 
#     print("Zero")
# else:
#     print("negative")

#Write a program to input a number and check whether it is even or odd using an if-else statement.
# num=int(input("Enter the number:"))
# if num % 2==0:
#     print("Even")
# else:
#     print("odd")
    

# A year is a leap year if it is divisible by 4 but not by 100, unless it’s also divisible by 400.
# Write a Python program to check whether a given year is a leap year or not.
 	
# year=int(input("Enter the number:"))
# if(year%4==0 and year%100!=0) or (year%400==0):
#     print(f'{year} is the leap year')
# else:
#     print(f"{year} is not a leap year")

#Write a program that takes two numbers from the user and prints which one is greater.
# num1=int(input("Enter the number 1:"))
# num2=int(input("Enter the number2:"))
# if num1 > num2:
#     print(f"{num1} is greater than {num2}")
# else:
#     print(f"{num2} is graeter than {num1}")


#Ask the user for their age. If the age is 18 or more, print “Eligible to vote”, else print “Not eligible
# age=18
# if age>=18:
#     print("able to vote")
# else:
#     print("not able to vote")

# Grade Checker
# Accept marks from the user and print the grade:
#  	Marks >= 90 → Grade A  
# 75–89 → Grade B  
# 60–74 → Grade C  
# 40–59 → Grade D  
# Below 40 → Fail

# marks=int(input("Enter the marks:"))
# if marks>=90:
#     print("Grade A")
# elif marks>=75:
#     print("Grade B")
# elif marks>=60:
#     print("Grade C")
# elif marks>=40:
#     print("Grade D")
# else:
#     print("fail")


# 	Number Type Checker
# Ask the user to enter a number. Check:
# 	If it is positive, check if it’s even or odd.
#	If it’s negative, print “Negative number”.
# If it’s zero, print “Zero


# num=int(input("Enter the number:"))
# if num > 0:
#     if num % 2 == 0:
#         print("Even")
#     else:
#         print("Odd")
# elif num < 0:
#     print("Negative")
# else:
#     print("Zero")

# simple Calculator
# Ask the user to input two numbers and an operator (+, -, *, /). Use if-else to perform the correct operation and show the result.

num1= int(input("Enter the number:"))
num2= int(input("Enter the number:"))
op = input("enter the operato(+,_,*,/):")
if op == "+":
    print(num1 + num2)
elif op == "-":
    print(num1-num2)
elif op == "*":
    print(num1*num2)
elif op == "/":
    if num2==0:
        print("division not possible")
    else:
        print(num1/num2)
else:
    print("invalid")




