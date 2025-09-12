# # List = collections oredered hetregenous
# list=[1,2,3,6,[-7, -9], "str1"]
# # print(len(list))
# # print(list[4][1])
# # print(list[1:4])
# # print(list[5:4:-1])
# # #print(list+[2,4,6]) # add the last

# # list=list+[7]
# # print(list)
# # list.append(7)
# # list.append(17)
# # print(list)
# # list.append([2,3,4])
# # print(list)

# # #Extend=> it can work more than one arguments
# # list.extend([71,88,92,[1,2,3]])
# # print(list)
# # #list.extend(88)
# # list.extend([88])
# #print(list)

# # insert(index, element)
# list.insert(0, [77,76,67])
# print(list)
# list.insert(3,[99])
#print(list)

# removeing elements
# list.clear()
# print(list)

#pop()

#list=[1,2,-7, [4,5]]
# ele=list.pop(2)
# print(ele)

#remove(element)
# list=[1,2,3, 2,[4,52,2,5]]
# # list.remove(2)
# # print(list)

# # list.count(2)
# # print(list)

# fre=list.count(2)
# for i in range(fre):
#     list.remove(2)
# print(list)

# list=[1,2,3,45,6]
# if 3 in list:
#     list.remove(3)
#     print(list)

# list=[1,2,3,4]
# print(list.index(2))

# #reverse
# print(list[::-1])
# list.reverse()
# print(list)

# list=[1,-3,77,99,4,30,74]
# list.sort(reverse=True)
# print(list)

# list=[1,-3,77,99,4,30,74]
# list.sort()
# print(list)

#count=0
# list=[1,2,3,2,6,2,9,2,4]
# # for i in list:
# #     if i==2:
# #         count+=1
# # print(count)

# print(list.count(2))

# l=[1,2,3,4,5,6]
# b=l.copy()
# l.pop()
# print(l,b)
# l.delete(2)
# print(l)
  
   #TUBLE

# t=(1,2,3,4,5,6,5,7,5)
# print(t)
# print(t.index(2))
# print(len(t))
# print(t.count(5))
 
#String Inbuilt function
#comes both mutable,immutable
# s="Ramanji"
# To get char to ascii - ord(char)
#to change ascii to char- chr(ascii value)
#s.upper() to convert lower case to upper case.
#s.lower() to convert upper case to lower case
# to check lower or not s.islower()
# to check upper or not s.isupper()
# in one word firsta lettr 
#s="Ramanji" op:rAMANJI  
# print(s.lower())
# print(s.upper())
# print(s.islower())
# print(s.isupper())
# print(s.swapcase())
#s. capitalize() to covert   first char of first word to upper in  a string
# trimming
#lstrip()
#rstrip()
# strip used to remove the spaces in a string {right strip,left trip}

#list and tuple in built function
# s='Ramanji waas Good boy'
# print(s.title())

s=" i am java student"
print(s.replace("java", "python"))







