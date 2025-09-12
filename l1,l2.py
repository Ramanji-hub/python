# # evel 1:

# # What is the output of type(10.5)?
# s=10.5
# print(type(s))

# # Create a list containing numbers 1 to 5 and print its type.
# list=[1,2,3,4,5]
# print(type(list))

# # Convert a string "123" into an integer.
# str="123"
# print(int(str))

# # Level 2:
# # 4. What will be the output of the following?

# a = [1, 2, 3]
# b = a
# b.append(4)
# print(a)
# print(b)


# # What is the difference between mutable and immutable datatypes? Give examples.

# # Write a program to count how many times each data type occurs in this list:

# #data = [1, 3.5, "hello", [1,2], (4,5), True]
# data = [1, 3.5, "hello", [1, 2], (4, 5), True, {"a": 1}, 7, False]

# # Dictionary to store counts
# type_count = {}

# for item in data:
#     t = type(item)             # get the type of the item
#     if t in type_count:
#         type_count[t] += 1     # increase count if type already exists
#     else:
#         type_count[t] = 1      # first time this type appears

# # Print results
# for t, count in type_count.items():
#     print(f"{t.__name__}: {count}")

# # 2️⃣ Conditional Statements

# # Level 1:

# # Write a program to check if a number is positive, negative, or zero.

# # Write a program that checks if a given number is even or odd.

# # Level 2:
# # 3. Write a program that finds the largest of three numbers.
# # 4. A student gets marks input. Print "Pass" if marks ≥ 40 else "Fail". If marks ≥ 75 also print "Distinction".
# # 5. Write a program to check if a year is leap year.

# # 3️⃣ Functions

# # Level 1:

# # Write a function to add two numbers.

# # Write a function to return the factorial of a number.
# def factorial_iter(n):
#     # if n < 0:
#     #     return "Factorial not defined for negative numbers"
#     fact = 1
#     for i in range(1, n+1):
#         fact *= i
#     return fact

# # Example
# print(factorial_iter(5))  # Output: 120

# # Level 2:
# # 3. Write a function to check if a number is prime.
# def is_prime(n):
#     if n <= 1:       # 0, 1, and negatives are not prime
#         return False
#     for i in range(2, int(n**0.5) + 1):  # check divisors up to √n
#         if n % i == 0:
#             return False
#     return True

# # Example
# print(is_prime(2))   # True
# print(is_prime(15))  # False
# print(is_prime(17))  # True

# # 4. Write a function that takes a list and returns the sum of even numbers only.
# def sum_of_evens(numbers):
#     total = 0
#     for num in numbers:
#         if num % 2 == 0:   # check even
#             total += num
#     return total

# # Example
# print(sum_of_evens([1, 2, 3, 4, 5, 6]))   # Output: 12 (2+4+6)

# # 5. Write a recursive function to calculate Fibonacci numbers.


# # 4️⃣ Lambda Functions

# # Level 1:

# # Write a lambda function to add 10 to a given number.
# add_ten = lambda x: x + 10

# # Use a lambda to get the square of a number.
# square = lambda x: x * x

# # Level 2:
# # 3. Write a lambda that checks if a number is even.
# is_even = lambda x: x % 2 == 0

# # 4. Write a lambda function to return the maximum of two numbers.
# maximum = lambda a, b: a if a > b else b

# # 5. Create a lambda function that reverses a string.
# reverse_string = lambda s: s[::-1]

# # 5️⃣ map()

# # Level 1:

# # Use map() to square each number in [1, 2, 3, 4].
# numbers = [1, 2, 3, 4]
# squares = list(map(lambda x: x * x, numbers))
# print(squares)

# # Convert all strings in ['a', 'b', 'c'] to uppercase using map().
# letters = ['a', 'b', 'c']
# uppercase = list(map(lambda s: s.upper(), letters))
# print(uppercase)

# # Level 2:
# # 3. Use map() with a lambda to double only positive numbers in [-2, -1, 0, 1, 2, 3].
# numbers = [-2, -1, 0, 1, 2, 3]
# doubled = list(map(lambda x: x * 2 if x > 0 else x, numbers))
# print(doubled)

# # 4. Write a program using map() to convert a list of temperatures in Celsius to Fahrenheit.
# # Celsius to Fahrenheit formula: (C × 9/5) + 32

# celsius = [0, 20, 30, 40, 100]

# fahrenheit = list(map(lambda c: (c * 9/5) + 32, celsius))

# print("Celsius:", celsius)
# print("Fahrenheit:", fahrenheit)

# # 6️⃣ filter()

# # Level 1:

# # Use filter() to get only even numbers from [1,2,3,4,5,6].
# nums = [1,2,3,4,5,6]
# evens = list(filter(lambda x: x % 2 == 0, nums))
# print(evens)   # [2, 4, 6]

# # Use filter() to keep only strings that start with "a" from ['apple', 'ball', 'ant', 'cat'].
# words = ['apple', 'ball', 'ant', 'cat']
# a_words = list(filter(lambda s: s.startswith('a'), words))
# print(a_words)  # ['apple', 'ant']

# # Level 2:
# # 3. Use filter() to remove negative numbers from [-5, -2, 0, 3, 7].
# nums = [-5, -2, 0, 3, 7]
# non_negative = list(filter(lambda x: x >= 0, nums))
# print(non_negative)  # [0, 3, 7]

# # 4. Write a program using filter() to get all prime numbers from a list [2, 3, 4, 5, 6, 7, 8, 9, 10].
# def is_prime(n):
#     if n <= 1:
#         return False
#     if n <= 3:
#         return True
#     if n % 2 == 0:
#         return False
#     i = 3
#     while i * i <= n:
#         if n % i == 0:
#             return False
#         i += 2
#     return True

# nums = [2, 3, 4, 5, 6, 7, 8, 9, 10]
# primes = list(filter(is_prime, nums))
# print(primes)  # [2, 3, 5, 7]

# # 7️⃣ reduce() (from functools)

# # Level 1:

# # Use reduce() to calculate the sum of [1,2,3,4,5].
# from functools import reduce
# nums = [1,2,3,4,5]
# total = reduce(lambda a, b: a + b, nums)
# print(total)   # 15
# # (Note: built-in sum(nums) is simpler in real code.)

# # Use reduce() to find the product of [1,2,3,4,5].
# product = reduce(lambda a, b: a * b, nums)
# print(product)  # 120

# # Level 2:
# # 3. Use reduce() to find the maximum element in [10, 25, 5, 99, 67].
# vals = [10, 25, 5, 99, 67]
# maximum = reduce(lambda a, b: a if a > b else b, vals)
# print(maximum)  # 99
# # (Alternative: max(vals) is simpler.)

# # 4. Use reduce() to concatenate all strings in ["Python", "is", "fun"] → "Python is fun".
# words = ["Python", "is", "fun"]
# sentence = reduce(lambda a, b: a + " " + b, words)
# print(sentence)  # "Python is fun"

# # Would you like me to also provide answers + step-by-step explanation for these, so you can practice and cross-check?

# # ChatGPT can make mistake

# ch = input("Enter a character: ").lower()

# if ch in "aeiou":
#     print("Vowel")
# else:
#     print("Consonant")/

# for num in range(2, 51):
#     prime = True
#     for i in range(2, int(num**0.5)+1):
#         if num % i == 0:
#             prime = False
#             break
#     if prime:
#         print(num, end=" ")

# nums = [5, 8, 12, 3, 9]
# max_val = nums[0]
# for n in nums:
#     if n > max_val:
#         max_val = n
# print("Max =", max_val)

# list=[1,2,3,6,8]
# print(max(list))

n = 5
for i in range(n):
    num = 1
    print(" " * (n-i), end="")
    for j in range(i+1):
        print(num, end=" ")
        num = num * (i-j) // (j+1)
    print()



