#Defining class
class dog:
	
	# Defining a method inside the class
	#__init__() is a constructor method that runs automatically and used to initialize object data.
	#self refers to current object and allowing each object to sotre and access its own data
	def __init__ (self, name, age):
		
		#Instance attributes they are unique to each Dog object created from the class
		self.name = name
		self.age = age

	#Object created from the class Dog with vlaues and their output
dog1 = dog('Tuffy', 12)
print(dog1.name)
print(dog1.age)


