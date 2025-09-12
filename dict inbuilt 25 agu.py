#DICTIONARY In built functions
#A dictionary is a collections of key-value pairs, where each key is unique.

#get(key, default=None)

#Returns value for the key if it exists; otherwise returns default none.
d={
    "name":"ramanji","age":22
}
print(d.get("name"))     #ramanji
print(d.get("age"))      #22
print(d.get("gender"))   #None

#keys()
#returns a view object of dictionary keys.
d={"a":1,"b":2,"c":3}
print(d.keys())          #dict_keys(['a', 'b', 'c'])

#Values()
#return a view object of dictionary values.
d={"a":1,"b":2,"c":3}
print(d.values())        #dict_values([1, 2, 3])

# items()
#return a view objects of (key,value) tuples.
d={"a":1,"b":2}
for k, v in d.items():      #a 1
    print(k,v)              #b 2

#UPDATE(other)
#updates and adds news key to the dictionary with key-value pairs from another dictionaryor itrerable.
d={"a":1,"b":2,"c":3}
d.update({"e": 4})
print(d)                   #{'a': 1, 'b': 2, 'c': 3, 'e': 4}

d.update([("a",7)])
print(d)                  #{'a': 7, 'b': 2, 'c': 3, 'e': 4}

#POP(key,default)
#removes specified key and returns its value.
print(d.pop("a"))           #7

#POPitem()
#removes and returns the last inserted item. Applicable for dictionary after version 3.7
print(d.popitem())           #('e', 4)

#CLEAR
#removes all items from the dictionary.
d.clear()
print(d)                    #{}

print(d.clear())            #None

#copy()
#Returns a shallow copy. If values are mutable (like lists), changes in the copy will affect the original.
original = {'x': [1, 2]}
shallow = original.copy()
shallow['x'].append(3)
print(original)  # Output: {'x': [1, 2, 3]}


#fromkeys(keys, value=None)
#Creates a new dictionary from keys and a common value. If value is mutable (like a list), all keys share the same object.
keys = ['a', 'b']
new_d = dict.fromkeys(keys, 0)
print(new_d)  # Output: {'a': 0, 'b': 0}

#Edge Case:
new_d = dict.fromkeys(['x', 'y'], [])
new_d['x'].append(1)
print(new_d)  # Output: {'x': [1], 'y': [1]}


#zip(keys, values)
#Zip(keys, values) pairs up items from both lists. dict(zip(...)) converts those pairs into key-value pairs.
keys = ['a', 'b']
values = [1, 2, 3]
print(dict(zip(keys, values))) #Output: {'a’: 1, ‘b’: 2}








