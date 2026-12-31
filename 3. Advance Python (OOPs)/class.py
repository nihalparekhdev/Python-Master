#Defining class
class dog:

	# Defining a method inside the class
	#__init__() is a constructor method that runs automatically and used to initialize object data.
	#self refers to current object and allowing each object to sotre and access its own data
	def __init__ (self, name, age):
		
		#Instance attributes they are unique to each Dog object created from the class. They are dynamic and can be changed after the object is created.
		self.name = name
		self.age = age

#Object created from the class Dog with vlaues and their output
dog1 = dog('Tuffy', 12)
print(dog1.name)
print(dog1.age)

#Understand the methods and class attributes

class PlayerCharacter: 
	#class object attribute
    membership = True

    def __init__(self, name, age):
        if (PlayerCharacter.membership): #accessing class attribute using class name
            self.name = name
            self.age = age

    def run(self):
        print('run')
        return 'done'

    def shout(self, hello):
        print(f'my name is {self.name} and {hello}')
        return 'done'

player1 = PlayerCharacter('Cindy', 44)
player2 = PlayerCharacter('Tom', 22)
print(player1.name)
print(player2.name)
print(player1.run())
print(player1.shout('hello'))


