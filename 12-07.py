#operators
#operands
#print(2 + 3)

#operators
#Arthematic Operators => +,_, *, /,//,**,%
#Assigment operators =>=, +=............=%
#relational operators =>>,<,<=, >=,!=, ==
#logical operators =>and,or,not 
#Bitwise operators=> &, |, ^, ~, <<, >>
#Membership operators=> in ,not in
#terinory operator
#identity operators

#Arthematic Operators => +,_, *, /,//,**,%
#BODMAS rule 
#print(3**0)
  
#/, //, %
#num1,num2=(10,0)
# print(num1 / num2) Zerodivisionerror

#print(num1//num2)Zerodivisionerror
#print(num1%num2)Zerodivisionerror

#assigment operators

#num1 = 55
#print(num1 + 5)
#print(num1)

# number = 36
# number += 45
#Bitwis Operators => &, |, ^, >>, <<, ~
# print(5 & 7)
# print(9 & 3)
# print(13 | 22 )
# print(bin(22))
# print(bin())

# To explain briefly:

# Step 1: Convert both numbers to binary.

# a = 5 → 0101 (binary)

# b = 3 → 0011 (binary)

# Step 2: Perform the bitwise AND operation (&) on corresponding bits:

# markdown
# Copy
# Edit
# 0101
# & 0011
# ------
# 0001
# Step 3: The result is 0001 in binary, which equals 1 in decimal.

# Final Output: The result of a & b is 1.

# The bitwise AND only keeps a 1 when both bits at the same position are 1. In all other cases, it results in 0.



# You said:
# same like this all bitwise operations give

# ChatGPT said:
# Sure! Let's go through all the bitwise operations, step by step, in the same style.

# 1. Bitwise AND (&)
# Explanation:

# a = 5 → 0101 (binary)

# b = 3 → 0011 (binary)

# Perform the bitwise AND:

# markdown
# Copy
# Edit
# 0101
# & 0011
# ------
# 0001
# Result: The result is 0001, which is 1 in decimal.

# 2. Bitwise OR (|)
# Explanation:

# a = 5 → 0101 (binary)

# b = 3 → 0011 (binary)

# Perform the bitwise OR:

# markdown
# Copy
# Edit
# 0101
# | 0011
# ------
# 0111
# Result: The result is 0111, which is 7 in decimal.

# 3. Bitwise XOR (^)
# Explanation:

# a = 5 → 0101 (binary)

# b = 3 → 0011 (binary)

# Perform the bitwise XOR:

# markdown
# Copy
# Edit
# 0101
# ^ 0011
# ------
# 0110
# Result: The result is 0110, which is 6 in decimal.

# 4. Bitwise NOT (~)
# Explanation:

# a = 5 → 0101 (binary)

# Perform the bitwise NOT. This flips all the bits:

# cpp
# Copy
# Edit
# ~0101 → 1010 (in two's complement, this is -6)
# Result: The result is -6 because in two's complement, the negative value is represented as the inverse plus one.

# 5. Left Shift (<<)
# Explanation:

# a = 5 → 0101 (binary)

# Perform the left shift by 1 position (shift left):

# yaml
# Copy
# Edit
# 0101 << 1 → 1010
# Result: The result is 1010, which is 10 in decimal. It's like multiplying by 2.

# 6. Right Shift (>>)
# Explanation:

# a = 5 → 0101 (binary)

# Perform the right shift by 1 position (shift right):

# yaml
# Copy
# Edit
# 0101 >> 1 → 0010
# Result: The result is 0010, which is 2 in decimal. It's like integer division by 2.

# Summary of Results:
# Operation	Expression	Binary Result	Decimal Result
# AND	5 & 3	0001	1
# OR	`5	3`	0111
# XOR	5 ^ 3	0110	6
# NOT	~5	1010	-6
# Left Shift	5 << 1	1010	10
# Right Shift	5 >> 1	0010	2

# Hope that clarifies it! Would you like to go deeper into any of these, or see a real-world application of these operations?