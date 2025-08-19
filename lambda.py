#syntax=lambda parameters:Expression. one line functions.any number of  parameters 

# ram=lambda a, b: a + b
# print(ram(2,3))


# example=lambda a,b,c,d:a+b-c*d
# print(example(4,5,3,2))

# #map
# # #map (function, iterable)

# def square(x):
#     return x**2
# print(list(map(square, [3,4,6,7,11,32])))
#print(list(map(lambda x: x**3,[2,3,4,567])))
#print(list(range(1,9)))


#filter
#filter (function, iterable)

#print(list(filter(lambda x: x %5 == 0 or x%3==0, [1,2,3,4,5,6,7,8,9])))

#reduce
#from functools import reduce
# print(reduce(lambda x,y: x+y,[1,2,3,4,5,6,7,]))
# print(reduce(lambda x,y: x*y,[1,2,3,4,5,6,7,]))

# list1 = ["string1", "string2", "string3"]
# print(reduce(lambda x,y:x+y, list1))

# print(reduce(lambda x, y: x if x>y else y, [1,2,5,7,11,-10]))
# print(reduce(lambda x, y: x if x<y else y, [1,2,5,7,11,-10]))

def check_even(x):
    if x % 2 == 0:
        return True
    return False
