def is_prime(n):
    if n<=1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n%i==0:
            return False
    return True
input1=int(input("Enter the number1"))
input2=int(input("Enter the number2"))
for num in range(input1, input2 + 1):
    if is_prime(num):
        print(num)
    