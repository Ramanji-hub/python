# # Functions
# # block of code ,which gets excuted whenever you call it.
# # print("calucate the volum e of sphere")
# # print((4/3)* 3.14 * (10 ** 3))
# # print("calucalte volume of the sphere")

# def calc_volume():
#     print("calucate the volume of sphere")
#     print((4/3)* 3.14 * (10 ** 3))
#     print("calucalte volume of the sphere")
# calc_volume()
# calc_volume()

# def calc_volume(r):
#     print("calucate the volume of sphere")
#     print((4/3)* 3.14 * (r ** 3))
# #     print("calucalte volume of the sphere")
# # calc_volume(3)
# # calc_volume(4)

# # def calucate(a,b):
# #     print(a+b)
# #     print(a-b)
# #     print(a*b)
# #     if b!=0:
# #         print(a/b)
# #         print(a//b)
# #         print(a%b)
# #     else:
# #         print("division not possible")
# # calucate(2,7)


# # def num(n):
# #     for i in range(1,11):
# #         print(n,"X",i,"=",n*i)
# #num(6)
# #num(7)

# # def sum1(n):
# #     sum=0
# #     for i in range(1, 11):
# #         sum+=i
# #     print(sum)
# # sum1(10)    

# # def product1(n):
# #     product=1
# #     for i in range(1, 11):
# #         product*=i
# #     print(product)
# # product1(10)   
# # 
# # 

# #Types of arguments
# #positional arguments

# # def calucate(a,b):
# #     print(a+b)
# #     print(a-b)
# #     print(a*b)
# #     if b!=0:
# #         print(a/b)
# #         print(a//b)
# #         print(a%b)
# #     else:
# #         print("division not possible")
# # calucate(2,7) 

# # #keyword arguments

# # calucate(a=2,b=7)
# # calucate(b=7,a=2)

# #default arguments
# def calucate(a=9,b=10):
#     print(a+b)
#     print(a-b)
#     print(a*b)
#     if b!=0:
#         print(a/b)
#         print(a//b)
#         print(a%b)
#     else:
#         print("division not possible")
# calucate(2,7) # In this case only user values can taken only.
# calucate(a=10,b=20)#   "" """"""""""""""""""""""""""""""


# def calucate(a=9,b): # it will give a error because default values are must after the parameter values.like(a,b=3)
#     print(a+b)
#     print(a-b)
#     print(a*b)
#     if b!=0:
#         print(a/b)
#         print(a//b)
#         print(a%b)
#     else:
#         print("division not possible")
# calucate(2,7) 

#combination of postional and keyword arguments
# simple_calculator(5, b=10) #we can write like this
# simple_calculator(b=10, 5) # we cannot write like this.

#Aribatory arguments
# def add(a,b):
#     print(a+b)

# def add(a,b,c):
#     print(a+b+c)

# add(2,4,)
# add(2,3,4)
# this are the method overloading beacuse different parameters has  same functions 
# here abc function only work 
# def add(a,*b):
#     print(a+sum(b))
    
# add(2,4)
# add(2,3,4)
# add(2,3,4,5)

#keyword arbitry arguments==>**
# def connect_to_db(*args):
#     print(args)
# connect_to_db('localhost;3300', 234, '2345', '3366')

# def connect_to_db(**kargs):
#     print(kargs)
# connect_to_db(db_loc='localhost;3300', db_pool= 234, db_password='2345', db_port='3366')


#Return statements

# def add(num1,num2):
#     print(num1+num2)

# add(2,5)


# def add(num1,num2):
#     return num1+num2

# result=add(10,5) # here return value mainly used to store the a variable where ever we want we can use that value
# print(result)
# print(result*2)

# # except return function are all void functions

# def multiply(num1, num2):
#     return num1*num2
# result=multiply(2,7)
# print(result)         #or print(multiply(2,7))without result variable.

# def check_even_odd(num1):
#     if num1%2==0:
#         return "even"
#     else:
#         return "odd"
# print(check_even_odd(4))
# print(check_even_odd(7)) 

# def simple_calc(a,b):
#     return a+b, a-b, a*b
# result=simple_calc(4,5)
# print(result)

# #Note: Return statement once executed can be considered as end of function call.

# def xyz():
#     print("venkat")
#     print("Ramanji")
#     return 5
# result=xyz()
# print(result)

# def check_ur_knowledge(num1):
#     for i in range(1,num1):
#         print(i)
#         if i ==9:
#             return 
#     return 55
# print(check_ur_knowledge(71))

# def number(num1):
#     if num1>0:
#         return 'positive'
#     elif num1<0:
#         return"negative"
#     elif num1==0:
#         return "Zero"
# print(number(0))


# def check_number(num1):
#     if num1>0:
#         return 'positive'
#     elif num1<0:
#         return"negative"
#     elif num1==0:
#         return "Zero"
# input_num=int(input("Enter the number"))
# result=check_number(input_num)
# print(result)

# def check_num(num1):
#     if num1%2==0:
#         return "Even"
#     else:
#         return "odd"
# print(check_num(56))

# def check_num(num1):
#     if num1%2==0:
#         print("Even")
#     else:
#         print("odd")
# check_num(26)


# def check_num(num1):
#     return ("even") if num1%2==0 else ("odd")
# print(check_num(9))

# def check_age(age):
#     return "eligible" if age>=18 else "Not eligible"
# print(check_age(5))

# def check_greater(num1,num2):
#     return print("num1 is greater than num2") if num1>num2 else print("num2 is graeter than num1")
# print(check_greater(23,9))

# def check_results(marks):
#     return "pass" if marks>=40 else "fail"
# print(check_results(45))

# def simple_calc(num1,num2,op):
#     if op == "+":
#         print(num1+num2)
#     elif op == "-":
#         print(num1-num2)
#     elif op == "*":
#         print(num1*num2)
#     elif op =="/":
#         print(num1/num2) if num2!=0 else print("Division not possible")
#     else:
#         print("invalid")
# ip_num1=float(input("Enter num1 :"))
# ip_num2=float(input("Enter num2 :"))
# in_op=input("Enter the operator")
# simple_calc(ip_num1, ip_num2, in_op)

# def check_greater(num1,num2,num3):
#     if num1>num2 and num1>num3:
#         print("num1 greater")
#     elif num2>num1 and num2>num3:
#         print("num2 is greater")
#     else:
#         print("num3 is greate")
# num1=int(input("Enter the num1")) 
# num2=int(input("Enter the num2"))
# num3=int(input("Enter the num3"))
# check_greater(num1,num2,num3)

# def check_year(year):
#     if year%400==0 or (year%4==0 and year%100!=0):
#         return "leap year"
#     else:
#         return "not a leap year"
# print(check_year(2016))

# i=1
# while i<=100:
#     print(i)
#     i+=1

# def print_numbers():
#     i = 1
#     while i <= 100:
#         print(i, end=" ")
#         i += 1

# print_numbers()

# i=1
# while i<=100:
#     if i%2==0:
#         print(i)
#     i+=2


# prime number function- return true or false
# input1-200
# input2-400

# def prime(n):
#     if n<=1:
#         return "False"
#     for i in range(2, int(n**0.5)+1):
#         if n % i==0:
#             return "False"
#     return "True"
# input1=int(input('nter the number'))
# input2=int(input('nter the number'))
# for i in range(input1,input2 +1):
#     if prime(i):
#         print(i)

# n=10
# num1=0
# num2=1
# for i in range(0, n):
#     print(num1)
#     new_num=num1+num2
#     num1=num2
#     num2=new_num
    
#armstrong number
#153
#1634

#to find number of digits in the number - 2ways.
#string conversion
#using while loop again


# num1=153
# original_num1=num1
# sum=0
# no_of_digits=len(str(original_num1))
# while num1>0:
#     rem=num1%10
#     sum+=rem**no_of_digits

#     num1=num1//10
# print(sum)
# if sum==original_num1:
#     print("Aramstrong number")
# else:
#     print("not armstrong number")

# def num(n):
#     original=n
#     digit=len(str(original))
#     sum=0
#     while n>0:
#         rem=n%10
#         sum+=rem**digit
#         n=n//10
#     if sum==original:
#         print("Armstrong")
#     else:
#         print("Not armstrong")
# num(153)

# start=100
# end=500
# for num in range(start, end + 1):
    
#     digit = len(str(num))
#     sum=0
#     for rem in str(num):
#         sum+=int(rem)** digit
#     if sum==num:
#         print(num)







 
 
 

    