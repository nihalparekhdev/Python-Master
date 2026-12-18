#Set methods
my_set = {1, 2, 3, 4, 5}
new_set = {6, 7, 8}

my_set.update(new_set)
print(my_set)  # Output: {1, 2, 3, 4, 5, 6, 7, 8}

my_set.remove(3)
print(my_set)  # Output: {1, 2, 4, 5

my_set.discard(10)  # Does not raise an error if the element is not found
print(my_set)  # Output: {1, 2, 4, 5}

my_set.difference_update({2, 4})
print(my_set)  # Output: {1, 5}

my_set.difference_update({1, 5})
print(my_set)  # Output: set()  

my_set.union({9, 10})
print(my_set)  # Output: set()  (union does not modify the original set


