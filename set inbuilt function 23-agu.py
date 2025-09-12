#SET it unordred 

#add()
#remove()  remove particlear value f in case value not present it will give a error
# discard if in case value not present in that set it will not give any error give the previous set
#pop()
#clear()
#union # return all the elements in set1 and set2 without dulipactes
#inter section
# difference
# symmetric_difference except common value give all the values.
# disjoint set  without any coomon elements give boolen values(True,False)
#set is mutable but elements are in immutable.
#issubset(other_set) check if all elments of the set are in another. return TRue or False.
#issuperset(othr_set): checks if the set contains all elements of another set return True or False.


# list=[1,2,3,"ram","venkat", 6,7]
# list.sort()
# print(list)


# list1=['ball', "apple","elephant","dog"]
# list1.sort()
# print(list1)

# list1=['ball', "apple","elephant","dog"]
# list1.sort(key = len)
# print(list1)

# list2=[[1,2,3],[-3,4,5,6],[0.5,7,19]]
# list2.sort(key = lambda x : x[0])
# print(list2)

# list2=[[1,2,3],[-3,4,5,6],[0.5,7,19]]
# list2.sort(key = lambda x : x[2])
# print(list2)

# list2=[[1,2,3],[-3,4,5,6],[0.5,7,19]]
# list2.sort(key = lambda x : x[2])
# print(list2)

#COPY
list1=[1,2,3,[4,5,6]]
#list1.copy()
# list2 = list1
# list1.append(5)
# print(list2)

list3=list1.copy()
print(list3)
print(list1)
list1[1]=99
print(list3)
print(list1)


#Shallow Copy and DEEEP copy.