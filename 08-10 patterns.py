# n = 6
# for i in range(n):
#     for sp in range(n-i-1):
#         print(" ", end="")
#     for j in range(n):
#         if i >=j :
#             print("*", end=" ")
#     print()

#      * 
#     * * 
#    * * *
#   * * * *
#  * * * * *
# * * * * * *

# n = 6
# for i in range(n):
#     for sp in range(i):
#           print(" ",end="")
#     for j in range(n):
        
#             print("*", end=" ")
#     print()

# * * * * * * 
#  * * * * * * 
#   * * * * * *
#    * * * * * * 
#     * * * * * *
#      * * * * * *

# n = 7
# for i in range(n):
#     for j in range(n):
#         if (i >= j and i+j<=n-1) or (i <= j and i + j >=n-1):
#             print("*", end=" ")
#         else:
#             print(" ",end=" ")
        
#     print()

# *           * 
# * *       * * 
# * * *   * * *
# * * * * * * *
# * * *   * * *
# * *       * *
# *           *
# n=5
# cur=1
# for i in range(n):
#     for j in range(n):
#         if i>=j:
#             print(cur,end=" ")
#             cur+=1
#         else:
#             print(" ", end=" ")
#     print()

# 1
# 2 3       
# 4 5 6
# 7 8 9 10
# 11 12 13 14 15

# n=5

# for i in range(n):
#     cur=1
#     for j in range(n):
#         if i>=j:
#             print(cur,end=" ")
#             cur+=1
#         else:
#             print(" ", end=" ")
#     print()

# 1
# 1 2       
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5

# n = 6
# for i in range(n):
#     for sp in range(n-i-1):
#         print(" ", end="")
#     for j in range(n):
#         if i >=j :
#             print(i+1, end=" ")
#     print()

#      1 
#     2 2 
#    3 3 3
#   4 4 4 4
#  5 5 5 5 5
# 6 6 6 6 6 6

# visible=True
# n = 7
# for i in range(n):
#     if i % 2==0:
#         visible = True
#     else:
#         visible = False
#     for j in range(n):
#         if (i >= j and i+j<=n-1):
#             if visible == True:
#                 print("*", end=" ")
#                 visible = False
#             else:
            
#                 print(" ",end=" ")
#                 visible = True
#         else:
#             print(" ",end=" ")
#     print()

# *
#   *
# *   *
#   *   *
# *   *
#   *
# *

#pascal triangle
# n=5
# for i in range(n):
#     start=1
#     for sp in range(n-i-1):
#         print("",end=" ")
#     for j in range(n):
#         if i >= j:
#             print(start,end=" ")
#             start=start * (i-j)//(j + 1)
#     print()
#      1 
#    1 1 
#   1 2 1
#  1 3 3 1
# 1 4 6 4 1

#TasK
# #'(a+b/(e*f)-[f*g])'

# # str1='(a+b/(e*f)-[f*g])'
# # str2=[]
# # for i in str1:
# #     if i not in ['(',')',']','['] :
# #         str2.append(i)
# # new_str=''.join(str2)
        
# # print(new_str)

#return to a+b/e*f-f*g

#Reverse a in a string in many ways.
str1="Venkat Ramanji"
st=str1[: : -1]
print(st)

str2="Venkat Ramanji"
st1=''.join(reversed(str2))
print(st1)

str3="Venkat Ramanji"
rev=''
for ch in str3:
    rev = ch + rev
print(rev)

def reverse_string(s):
    if len(s) == 0:
        return s
    else:
        return reverse_string(s[1:]) + s[0]
print(reverse_string("Venkat Ramanji"))

str4="Venkat Ramanji"
i=len(str4)-1
rev=""
while i>=0:
    rev += str4[i]
    i -=1
print(rev)

str1 = "Venkat Ramanji"
lst = list(str1)
lst.reverse()
print(''.join(lst))

# number of vowels and consonants and number of spaces in the given list.
str10="Ramanji venkat io weart"
vowels="aeiou"
count_vowels=0
consonant_count=0
space_count=0
for i in str10:
    if i in vowels:
        count_vowels+=1
    elif i.isalpha():
        consonant_count +=1
    elif i == " ":
        space_count+=1
print("vowels:",count_vowels)
print("consonant:",consonant_count)
print("space:",space_count)


# print non repating vowels
 
str1="printer is working"
dict1 = {}
for i in str1:
    if i in "aeiou":

        dict1[i]=dict1.get(i, 0)+1
print(dict1)
for key, value in dict1.items():
    if value == 1:
        print(key)