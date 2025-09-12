# LIST=> list is a collection ordered and mutable collection that can hold multiple items in a single variable.
# list built-in functions

# ADD
list4=[1,2,3,"Venkat", "Ramanji"]
list1=list4+["ram"]
print(list1)                   #[1, 2, 3, 'Venkat', 'Ramanji', 'ram']

#Append
list1.append(9)
print(list1)                   #[1, 2, 3, 'Venkat', 'Ramanji', 'ram', 9]

#pop
list1.pop()
print(list1)                 #[1, 2, 3, 'Venkat', 'Ramanji', 'ram']

list1.pop(2)
print(list1)              #[1, 2, 'Venkat', 'Ramanji', 'ram'] # it takes the index value.

#Remove()
list1.remove(2)
print(list1)              #[1, 'Venkat', 'Ramanji', 'ram'] it can take the postional or a particular value.


#index
print(list1[3])

print(list1[::-1])

#insert #list.insert(index, element)

list1.insert(4,"srinu")
print(list1)

#extend
list2=[200,300,"Ramu"]
list1.extend(list2)
print(list1)

# length
print(len(list1))     #8

#Max()
list2=[3,4,5,33,66]
print(max(list2))       #66


#min()
list2=[3,4,5,33,66]
print(min(list2))      #3

#sum
list2=[3,4,5,5,5,33,66]
print(sum(list2))      #111

#Sort
list2.sort()
print(list2)
print(sorted(list2,reverse=True)) #[66, 33, 5, 5, 5, 4, 3]

#count()
print(list2.count(5))   #3

#reverse()
list1.reverse()
print(list1)           #['Ramu', 300, 200, 'srinu', 'ram', 'Ramanji', 'Venkat', 1]


#Shallow copy
copy_list=list1.copy()
print(copy_list)          #['Ramu', 300, 200, 'srinu', 'ram', 'Ramanji', 'Venkat', 1]


#True (all elements are non-zero → True)
print(all(list1))   #True

#print(any(list2))   # True (at least one non-zero → True)
print(any(list1))    #True

print(type(list))   #<class 'list'>
print(type(list1))  #  ''     ''
print(type(list2))  #  ''     ''

# zip=>zip() → pairs elements of multiple lists together.

name=['ram', "venkat","srinu"]
age=[22,44,55]
zipped=list(zip(name, age))
print(zipped)                #[('ram', 22), ('venkat', 44), ('srinu', 55)]

#enumarate=> give the values with index
name=['ram', "venkat","srinu"]
age=["two","four"]
enu=list(enumerate(zip(name,age)))
print(enu)           #[(0, ('ram', 'two')), (1, ('venkat', 'four')), (2, ('srinu', 'five'))]


#default

name=['ram', "venkat","srinu"]
age=["two","four"]
enu=list(enumerate(zip(name,age)))
print(enu)             #[(0, ('ram', 'two')), (1, ('venkat', 'four'))]



#So:

#zip() → pairs values from multiple lists.

#enumerate() → gives index.

#enumerate(zip(...)) → gives index + multiple paired values

"""
#List Methods (work only on lists)

append()

extend()

insert()

remove()

pop()

clear()

index()

count()

sort()

reverse()

copy()


#General Built-in Functions that work on lists

len() → length of list

max() → maximum value

min() → minimum value

sum() → sum of elements (if numeric)

sorted() → returns a new sorted list

any() → True if at least one element is True

all() → True if all elements are True

enumerate() → gives index + value pairs

zip() → combine multiple iterables into tuples

list() → convert an iterable into a list

type() → get the type of the object

reversed() → returns an iterator that reverses the list
"""

# TUPLE=>  A tuple is an ordered, immutable collections in python that can store multiple items(like integers, strings,lists)

"""
Tuple Methods (very few)

Python tuples have only 2 methods:

count(x) → returns how many times x appears in the tuple.

index(x) → returns the index of the first occurrence of x.


Built-in Functions that work on tuples

Even though tuples have few methods, many general built-in functions can be used on them (same as lists):

len(tuple) → length of tuple

max(tuple) → maximum value

min(tuple) → minimum value

sum(tuple) → sum of elements (if numeric)

sorted(tuple) → returns a new sorted list (tuple remains unchanged)

any(tuple) → True if at least one element is True

all(tuple) → True if all elements are True

tuple(iterable) → converts an iterable into a tuple

enumerate(tuple) → gives index + value pairs

zip(tuple1, tuple2, …) → combines multiple iterables into tuples
"""

tuple4=(1,2,5,7,7,7,8,0,"ram", "venkat",[1,2,3,7])
print(tuple4)  #(1, 2, 5, 7, 'ram', 'venkat', [1, 2, 3])

#count
print(tuple4.count(7)) #3
print(tuple4.count("ram"))#1

#index
print(tuple4[6])    #8
print(tuple4[9][2]) #3 

#length
print(len(tuple4))  #10

#max()
tuple1=(1,2,44,55,78,44,2)
print(max(tuple1))      #78

#min()
print(min(tuple1))  #1

#sum()
print(sum(tuple1))  #226

#sorted
t1=sorted(tuple1)
print(t1)    #[1, 2, 2, 44, 44, 55, 78]

desc=tuple(sorted(t1, reverse=True))
print(desc)   #(78, 55, 44, 44, 2, 2, 1)

#any() any element atleast one non-zero
print(any(tuple4))  #True

#all() all elements are non-zero
print(all(tuple4))  #False

list10=[1,2,3,4]
tuple10=tuple(list10)
print(tuple10)  #(1, 2, 3, 4)

#enumarate=> 
t2=("arm","venkat",8)
print(list(enumerate(t2)))

#zip=> combined two tuples
t3=(1,2,3)
print(list(enumerate(zip(t2,t3))))

#SET
"""
Python set Built-in Functions
Function	Description
add(x)	Adds element x to the set
clear()	Removes all elements from the set
copy()	Returns a shallow copy of the set
difference(other_set)	Returns elements present in this set but not in other_set
difference_update(other_set)	Removes elements of other_set from this set
discard(x)	Removes element x if it exists (no error if not found)
remove(x)	Removes element x, raises error if not found
pop()	Removes and returns a random element from the set
intersection(other_set)	Returns common elements of both sets
intersection_update(other_set)	Updates the set with common elements
union(other_set)	Returns all unique elements from both sets
update(other_set)	Adds elements from another set (like union, but modifies the set)
isdisjoint(other_set)	Returns True if no common elements exist
issubset(other_set)	Returns True if all elements of this set are in other_set
issuperset(other_set)	Returns True if this set contains all elements of other_set
symmetric_difference(other_set)	Returns elements in either set but not in both
symmetric_difference_update(other_set)	Updates the set with symmetric difference
len(set)	Returns number of elements in the set
max(set)	Returns largest element (for comparable items)
min(set)	Returns smallest element
sum(set)	Returns sum of elements (if numeric)
sorted(set)	Returns a sorted list of elements.
"""
#SET=> an unordered collections of unique elements
#not allow dupilcates.
#set is mutable but elements are immutable.

set3={1,2,3,"ram","venkat",4,5,6}
print(set3) #{1, 2, 3, 4, 5, 6, 'venkat', 'ram'}

#ADD
set3.add(45)
print(set3)

# #clear
# set1.clear()
# print(set1)  #set()

#copy  shallow copy
set4=set3.copy()
print(set4)    #{1, 2, 3, 4, 5, 6, 45, 'venkat', 'ram'}

#.difference() returns a new set containing the difference, but it does not modify the original set.
set1 = {10, 20, 30, 40}
set2 = {30, 40, 50, 60}
diff = set1.difference(set2)
print("set1.difference(set2) =", diff)

#difference_update modifies in place
set1.difference_update(set2)
print("set1 after difference_update(set2) =", set1)  #set1 after difference_update(set2) = {20, 10}

#discard()
set1 = {10, 20, 30}
set1.discard(20)
print(set1)    #{10, 30}

#remove()
set1 = {10, 30}
set1.remove(10)
print(set1)  #{30}


set1 = {30, 40, 50}
x = set1.pop()
print("Popped:", x)
print("Remaining:", set1)

#Popped: 40
#Remaining: {50, 30}

a = {10, 20, 30}
b = {30, 40, 50}
print(a.intersection(b))

#{30}

#union all unique elements
a={10,20}
b={20,30}
print(a.union(b))  #{10, 20, 30}

#disjoint(other_set)
#isdisjoint(other_set) → True if no common elements
print({1, 2}.isdisjoint({3, 4})) #True
print({1, 2}.isdisjoint({2, 3})) #False

#issubset(other_set) → True if all elements inside other_set
print({1, 2}.issubset({1, 2, 3})) #True

#issuperset(other_set) → True if contains all elements of
print({1, 2, 3}.issuperset({1, 2}))

#symmetric_difference(other_set) → elements in either set but not both(remove common elements in the that set)
a = {1, 2, 3}
b = {3, 4, 5}
print(a.symmetric_difference(b)) #{1, 2, 4, 5}

#length
print(len(a))   #3
#max,min,sum, sorted

#DICTIONARY INBUILT FUNCTIONS
# A dictionary in Python is a collection of key–value pairs.

# Each item has a key (unique, immutable) and a value (can be any type).

# Dictionaries are unordered (before Python 3.7, order wasn’t preserved; from 3.7+, they keep insertion order).

# They are mutable, so we can change, add, or remove items.

#Python Dictionary Built-in Functions & Methods
# len(dict) → number of items
# d = {"a": 1, "b": 2, "c": 3}
# print(len(d))


# ✅ Output:

# 3

# 2. str(dict) → dictionary as a string
# print(str(d))


# ✅ Output:

# {'a': 1, 'b': 2, 'c': 3}

# 3. type(dict) → type of object
# print(type(d))


# ✅ Output:

# <class 'dict'>

# 4. dict() → create a dictionary
# d2 = dict(name="Ram", age=25)
# print(d2)


# ✅ Output:

# {'name': 'Ram', 'age': 25}

# 🔸 Dictionary Methods
# 5. get(key, default) → returns value, or default if not found
# print(d.get("a"))
# print(d.get("z", "Not Found"))


# ✅ Output:

# 1
# Not Found

# 6. keys() → all keys
# print(d.keys())


# ✅ Output:

# dict_keys(['a', 'b', 'c'])

# 7. values() → all values
# print(d.values())


# ✅ Output:

# dict_values([1, 2, 3])

# 8. items() → key-value pairs
# print(d.items())


# ✅ Output:

# dict_items([('a', 1), ('b', 2), ('c', 3)])

# 9. copy() → shallow copy of dict
# d2 = d.copy()
# print(d2)


# ✅ Output:

# {'a': 1, 'b': 2, 'c': 3}

# 10. clear() → removes all items
# d2.clear()
# print(d2)


# ✅ Output:

# {}

# 11. update(other_dict) → adds/updates keys from another dict
# d.update({"d": 4, "a": 10})
# print(d)


# ✅ Output:

# {'a': 10, 'b': 2, 'c': 3, 'd': 4}

# 12. pop(key, default) → removes key and returns value
# print(d.pop("b"))
# print(d)


# ✅ Output:

# 2
# {'a': 10, 'c': 3, 'd': 4}

# 13. popitem() → removes & returns last inserted item
# print(d.popitem())
# print(d)


# ✅ Output (order may differ by Python version):

# ('d', 4)
# {'a': 10, 'c': 3}

# 14. setdefault(key, default) → returns value if key exists, else inserts it
# print(d.setdefault("a", 100))  # already exists → returns 10
# print(d.setdefault("e", 50))   # adds new key e
# print(d)


# ✅ Output:

# 10
# 50
# {'a': 10, 'c': 3, 'e': 50}

# 15. fromkeys(iterable, value) → creates dict with given keys
# new_dict = dict.fromkeys(["x", "y", "z"], 0)
# print(new_dict)


# ✅ Output:

# {'x': 0, 'y': 0, 'z': 0}

#STRINGS:

# A string in Python is a sequence of characters enclosed in single quotes ('), double quotes ("), or triple quotes (''' ''' or """ """).

# Strings are immutable (cannot be changed after creation).

# They support indexing, slicing, and many built-in methods.

# str1 = 'Hello'
# str2 = "World"
# str3 = '''Python Programming'''
# print(str1, str2, str3)
# Output:
# Hello World Python Programming

# Common String Built-in Functions / Methods
# 1. len() → returns length of string
# python
# 
# s = "Python"
# print(len(s))
# ✅ Output:


# 6
# 2. upper() → converts to uppercase
# python

# print("hello".upper())
# ✅ Output:


# HELLO
# 3. lower() → converts to lowercase
# python

# print("HELLO".lower())
# ✅ Output:

# nginx
# Copy code
# hello
# 4. capitalize() → first letter capital, rest lowercase
# python
# Copy code
# print("python".capitalize())
# ✅ Output:

# nginx
# Copy code
# Python
# 5. title() → first letter of each word capital
# python
# Copy code
# print("python programming".title())
# ✅ Output:

# nginx
# Copy code
# Python Programming
# 6. strip() → removes spaces (leading/trailing)
# python
# Copy code
# print("   hello   ".strip())
# ✅ Output:

# nginx
# Copy code
# hello
# 7. lstrip() / rstrip() → removes spaces from left/right
# python
# Copy code
# print("   hello".lstrip())
# print("hello   ".rstrip())
# ✅ Output:

# nginx
# Copy code
# hello
# hello
# 8. replace(old, new) → replaces substring
# python
# Copy code
# print("I like Java".replace("Java", "Python"))
# ✅ Output:

# css
# Copy code
# I like Python
# 9. split(separator) → splits into list
# python
# Copy code
# print("apple,banana,grapes".split(","))
# ✅ Output:

# css
# Copy code
# ['apple', 'banana', 'grapes']
# 10. join(iterable) → joins with separator
# python
# Copy code
# words = ["I", "love", "Python"]
# print(" ".join(words))
# ✅ Output:

# css
# Copy code
# I love Python
# 11. find(substring) → returns first index of substring (or -1 if not found)
# python
# Copy code
# print("programming".find("gram"))
# ✅ Output:

# Copy code
# 3
# 12. count(substring) → counts occurrences
# python
# Copy code
# print("banana".count("a"))
# ✅ Output:

# Copy code
# 3
# 13. startswith() / endswith()
# python
# Copy code
# print("Python".startswith("Py"))
# print("Python".endswith("on"))
# ✅ Output:

# graphql
# Copy code
# True
# True
# 14. isalpha() → True if all letters
# python
# Copy code
# print("Hello".isalpha())
# print("Hello123".isalpha())
# ✅ Output:

# graphql
# Copy code
# True
# False
# 15. isdigit() → True if all digits
# python
# Copy code
# print("12345".isdigit())
# print("12ab".isdigit())
# ✅ Output:

# graphql
# Copy code
# True
# False
# 16. isalnum() → True if letters + numbers only
# python
# Copy code
# print("Python3".isalnum())
# print("Python 3".isalnum())
# ✅ Output:

# graphql
# Copy code
# True
# False
# 17. isspace() → True if only spaces
# python
# Copy code
# print("   ".isspace())
# print(" a ".isspace())
# ✅ Output:

# graphql
# Copy code
# True
# False
# 18. swapcase() → swaps uppercase ↔ lowercase
# python
# Copy code
# print("PyThoN".swapcase())
# ✅ Output:
#pYtHOn

# Integers
# int() → Converts a value into an integer
# x = int("123")     # converts string to integer → 123
# y = int(12.99)     # converts float to integer → 12

# 2. abs() → Returns absolute (positive) value
# print(abs(-10))   # 10
# print(abs(7))     # 7

# 3. pow() → Returns power (x^y)
# print(pow(2, 3))   # 8
# print(pow(5, 2))   # 25

# 4. divmod() → Returns quotient and remainder as a tuple
# print(divmod(10, 3))   # (3, 1) → quotient=3, remainder=1

# 5. round() → Rounds number to nearest integer (if float)
# print(round(12.7))   # 13
# print(round(12.2))   # 12

# 6. max() and min() → Largest / Smallest
# print(max(10, 25, 3))  # 25
# print(min(10, 25, 3))  # 3

# 7. sum() → Adds elements of an iterable
# nums = [1, 2, 3, 4]
# print(sum(nums))   # 10

# 8. type() → Shows the type of variable
# num = 100
# print(type(num))   # <class 'int'>

# 9. isinstance() → Checks if value belongs to a type
# print(isinstance(10, int))   # True
print(isinstance(10.5, int)) # False