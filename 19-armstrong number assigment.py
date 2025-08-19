num=int(input("Enter the number:"))
temp=num
sum=0
digits = len(str(num))
while num > 0:
    n=num%10
    sum+=n**digits
    num=num//10

if sum==temp:
    print("Armstrong")
else:
    print("Not Armstrong")

lower=int(input("Enter the number:"))
upper=int(input("Enter the number:"))
print(f"Armstrong number betwwen range{lower} and {upper} are :")
for num in range(lower, upper+1):
    temp=num
    sum=0
    digits = len(str(num))
    while temp > 0:
        n=temp%10
        sum+=n**digits
        temp=temp//10

    if sum==num:
        print(num)



