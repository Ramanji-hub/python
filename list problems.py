# #Write a program to create a list and print all its elements.
list10=[10,20,30,"hello"]
print(list10)

# #Write a program to access the first and last element of a list.
print(list10[0])
print(list10[3])

# Write a program to find the length of a list.
print(len(list10))

# Write a program to find the largest number in a list.
list1=[10,20,30,100]
largest=list1[0]
for i in list1:
    if [i]>list1:
        largest=i
print(largest)

# Write a program to find the smallest number in a list.
list1=[10,20,30,100]
smallest=list1[0]
for i in list1:
    if [i]<list1:
        smallest=i
print(smallest)

# Write a program to calculate the sum of all elements in a list.
list1=[10,20,30,100]
sum=0
for i in list1:
    sum+=i
print(sum)

# Write a program to check if a given element exists in a list or not.
list1=[10,20,30,100]
num=10
if num in list1:
    print("yes")
else:
    print("no")

# Write a program to reverse a list.
list1=[10,20,30,100]
rev=[]
for i in list1:
    rev=[i]+rev
print(rev)

# Write a program to sort a list in ascending order.
list2=[10,20,30,100,5,60]
print(sorted(list2))

list2=[10,20,30,100,5,60]
n=len(list2)
for i in range(n):
    for j in range(0,n-i-1):
        if list2[j] > list2[j+1]:
            list2[j], list2[j+1]=list2[j+1], list2[j]
print(list2) 

# Write a program to sort a list in descending order.
list2=[10,20,30,100,5,60]
print(sorted(list2, reverse=True))

list2=[10,20,30,100,5,60]
n=len(list2)
for i in range(n):
    for j in range(0,n-i-1):
        if list2[j] < list2[j+1]:
            list2[j], list2[j+1]=list2[j+1], list2[j]
print(list2) 
# Write a program to remove duplicate elements from a list.
list3=[10,20,30,100,5,60,5,20]
unique_list=list(set(list3))
print(unique_list)

list3=[10,20,30,100,5,60,5,20]
unique_list=[]
for i in list3:
    if i not in unique_list:
        unique_list.append(i)
print(unique_list)
    
# Write a program to copy one list into another.
list4=[10,20,30,100,5,60,5,20]
list5=list4.copy()
print(list4)

list4=[10,20,30,100,5,60,5,20]
list5=[]
for i in  list3:
    list5.append(i)
print(list4)
print(list5)

# Write a program to count how many times a particular element appears in a list.
list4=[10,20,30,100,5,60,5,20]
print(list4.count(5))

list4=[10,20,30,100,5,60,5,20]
count=0
num=5
for i in list4:
    if i==num:
        count+=1
print(count)


# Write a program to print only even numbers from a list.
list4=[10,20,30,100,5,60,5,20]
for i in list4:
    if i%2==0:
        print(i)

# Write a program to print only odd numbers from a list.
list4=[10,20,30,100,5,60,5,20]
for i in list4:
    if i%2!=0:
        print(i)

# Write a program to multiply all the numbers in a list.
list4=[10,20,30,100,5,60,5,20]
product=1
for i in list4:
    product=product*i
print(product)
    

# Write a program to find the second largest element in a list.
list4=[10,20,30,100,5,60,5,20]
largest=second_largest=list4[0]
for i in list4:
    if i > largest:
        second_largest=largest
        largest=i
    elif i>second_largest and i!=largest:
        second_largest=i
print(largest)
print(second_largest)

# Write a program to find the second smallest element in a list.

list4=[10,20,30,100,5,60,5,20]
smallest=second_smallest=list4[0]
for i in list4:
    if i < smallest:
        second_smallest=smallest
        smallest=i
    elif i<second_smallest and i!=smallest:
        second_smallest=i
print(smallest)
print(second_smallest)
# Write a program to remove an element from a specific index in a list.

list4 = [10, 20, 30, 100, 5, 60, 5, 20]
index_to_remove = 3   
new_list = []   
for i in range(len(list4)):
    if i != index_to_remove:  
        new_list.append(list4[i])

print("Original list:", list4)
print("After removing index", index_to_remove, ":", new_list)

# Write a program to insert an element at a specific index in a list.

list4 = [10, 20, 30, 100, 5, 60]
index_to_insert = 2   # position where we want to insert
element = 999         # element to insert

new_list = []   # create a new list

for i in range(len(list4)):
    if i == index_to_insert:
        new_list.append(element)   # insert at the exact index
    new_list.append(list4[i])      # copy original element

# if index_to_insert is at the end, handle separately
if index_to_insert >= len(list4):
    new_list.append(element)

print("Original list:", list4)
print("After inserting:", new_list)
