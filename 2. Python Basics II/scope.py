#Global scope 
a = 1




def parent():
	#Local or parent local scope
	a = 10
	def confusion():
		return a
	return confusion()

def built_in():
	return sum

#Here i accessed the global variable a and printed it
print(a)

#Here i accessed the parent local variable a and printed it because there was no local variable with the name a
print(parent())

#Here i accessed the built-in function sum and printed it because there was not local or global variable with the name sum
print(built_in())


#Global keyword as here a is assigned value 1 and if 
#we want to use it in some function then
#Here it uses the a from the top
def global_fun(a):
	a += 1
	return a

print(global_fun(global_fun(a)))