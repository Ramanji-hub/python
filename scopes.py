#Function Scope
#order=local scope>enclosed scope>Global scope>built scope

# Global Scope
# num1=10
# print(num1)
# if 3>2:
#     print(num1)
# for i in range(1,10):
#     print(num1)
# def check_scope():
#     print(num1)
# check_scope()

#Local Scope

# def check_function():
#     num2=10
#     print(num2)
# check_function()

# num=20
# def check_function():
#     num2=10
#     print(num2)
#     print(num)
# check_function()
# print(num)

#Enclosed Scope
def first_function():
    temp = "Good Morning"
    def second_function():
        print(temp)
    second_function()
    print(temp)
first_function()

#Built in Scope
#print(len("hi"))

































#Enclosed scope
# def first_function():
#     temp="Good Morning"
#     def second_function():
#         print(temp)
#     second_function()
#     print(temp)

# build in scope
# print(len("Hi"))            # preference order => LOCAL>ENCLOSED>GLOBAL SCOPE>BUILT 
   

# num1=25
# def test_function():
#     num1=40
#     a=num1
#     print(a)
# test_function()
# print(num1)

# num1=10
# def preference():
#     global num1
#     num1=20
#     print(num1)

# preference()
# print(num1)

# num1=10
# def preference():
    
#     num1=20
#     globals()["num1"]=50
#     print(num1)

# preference()
# print(num1)
# print(globals())


# num1=10
# def first_function():
#     num2=20
#     def second_function():
#         nonlocal num2
#         num2 = 40
#         print("hi")
#         print(num2)
#     second_function()
#     print(num2)
# first_function()
# print(num1)


# num2=10
# def first_function():
#     num2=20
#     def second_function():
#         num2=20
#         def third_function():
#             nonlocal num2
#             num2 = 30
#             print(num2)
#         third_function()
#         print(num2)
#     second_function()
#     print(num2)
# first_function()
