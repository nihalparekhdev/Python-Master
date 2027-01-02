class Employee:
	def __init__(self, name, salary):
		self.name = name 
		self.salary = salary
	
	def get_salary(self):
		return self.salary

employee1 = Employee('Nihal', 2000)
print(f'My name is {employee1.name} and salary is {employee1.get_salary()}.')

#Here the get salary uses the abstraction method 
#As here it does not know what is get_salary method going to 
#perform but it directly takes from the class and uses it
print(employee1.get_salary())