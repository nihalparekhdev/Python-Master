#parent or base class
class Animal():
	def __init__(self, name, power):
		self.name = name 
		self.power = power
	
	def attack(self):
		print(f'{self.name} attacks with the power of {self.power}')

#Child or derived class here it uses inheritance from the parent class Animal and uses its methods and attributes
class Dog(Animal):
	def dog_attack(self):
		print(f'{self.name} attacks with the power of {self.power}')


Dog1 = Dog('Bruno', 50)
Dog2 = Dog('Max', 60)
Dog1.attack()
#Here it uses the inherited method from the parent class Animal and uses it in the child class Dog
Dog1.dog_attack()
Dog2.dog_attack()