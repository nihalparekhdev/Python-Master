def super_fun(*args, **kwargs):
	total = 0
	for items in kwargs.values():
		total += items
	return sum(args) + total

print(super_fun(1,2,3,4,5,6,7, Info1=12,Info2=45))


#Its official declaration is like 

#Rule : params, *args, default parameters, **kwargs
#For example 

def super_test(name, *args, i=1, **kwargs):
	total = 0
	for items in kwargs.values():
		total += items
	return sum(args) + total

print(super_test("Test", 1, 2, 3, 4, 5, 6, 7, Info1=12, Info2=45))
