num1=int(input("Enter the number1:"))
num2=int(input("Enter the number2"))
lcm=max(num1,num2)
while True:
    if lcm%num1==0 and lcm%num2==0:
        break
    lcm+=1
print("lcm of this two numbers Is:" ,lcm)
