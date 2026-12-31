my_tuple = (1,2,3,4,5)
print(my_tuple [2])

#Tuple with multiple varaible declaration
x,y,z, *others = (1,2,3,4,5,6,7)
print(x)
print(y)
print(z)
print(others)

#Tuple methods
my_tuple = (1, 2, 3, 4, 5, 1, 2, 3)
print(my_tuple.count(1))  # Output: 2
print(my_tuple.index(3))  # Output: 2
