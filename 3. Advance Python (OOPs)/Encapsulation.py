class Employee:
	def __init__(self, name, salary):
		self.name = name 
		self.salary = salary
	
	def get_salary(self):
		return self.salary

#Here the object uses the encapsulation method where 
#Data is extracted from the data provided and the method coded
employee1 = Employee('Nihal', 2000)
print(f'My name is {employee1.name} and salary is {employee1.get_salary()}.')

print(employee1.get_salary())