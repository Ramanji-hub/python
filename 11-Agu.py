#Prime number =
#2, 3, 5, 7, 11, 13, 17, 19, 23

num1 = int(input('Enter a number')) #19

count = 0
for i in range(1, num1 + 1): #19
    if num1 % i == 0:
        count += 1


if count == 2:
    print('Number is a prime number')
else:
    print('Not a prime number')
