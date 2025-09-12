# write a program to calculate the factorial of a number using  a while loop.
# fact=1
# num=int(input("Enter the number:"))
# while num>0:
#     fact=fact*num
#     num=num-1
# print(fact)

#print all numbers from 1 to 100 that are divisuble by 3 and 5 using for loop.
# for i in range(1,101):
#     if i%3==0 and i%5==0:
#         print(i)

#implement a menu driven program wher the user can choose to:
# while True:
#     hoo=int(input("1.square 2.cube 3.add 4.sub 5.mult 6.div 7.float 8.modulation 9.Exit"))
    
    
#     if hoo==1:
#         num1=int(input("Enter the number"))
#         print(num1**2)

#     elif hoo==2:
#         num1=int(input("Enter the number"))
#         print(num1**3)

#     elif hoo==3:
#         num1=int(input("Enter the number"))
#         num2=int(input("Enter the number"))
#         print(num1+num2)

#     elif hoo==4:
#         num1=int(input("Enter the number"))
#         num2=int(input("Enter the number"))
#         print(num1-num2)

#     elif hoo==5:
#         num1=int(input("Enter the number"))
#         num2=int(input("Enter the number"))
#         print(num1*num2)

#     elif hoo==6:
        
#         num1=float(input("Enter the number"))
#         num2=float(input("Enter the number"))
#         if num2!=0:
#             print(num1/num2)
#         else:
#             print("invalid")

#     elif hoo==7:
        
#         num1=float(input("Enter the number"))
#         num2=float(input("Enter the number"))
#         if num2!=0:
#             print(num1//num2)
#         else:
#             print("invalid")

#     elif hoo==8:
        
#         num1=int(input("Enter the number"))
#         num2=int(input("Enter the number"))
#         if num2!=0:
#             print(num1%num2)
#         else:
#             print("invalid")

#     elif hoo==9:
#         print("Exiting program")
#         break

#     else:
#         print("Nothing")

#implement a userid and password.
# userid="Ramanji"
# passwordid="ram@123"
# attempts=3
# while attempts > 0:
#     personid=input("Enter the person id")
#     personpasword=input("Enter the password ")
#     if userid==personid and passwordid==personpasword:
#         print("login sucessfully")
#         break
#     else:
#         print("login fail")
#         attempts-=1
#     if attempts > 0:
#             print(f"Attempts left: {attempts}")
#     else:
#             print("No attempts left. Account locked.")
# string="ramanji"
# print(string[0:3:2])