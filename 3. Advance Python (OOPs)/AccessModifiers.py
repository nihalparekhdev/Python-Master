#Public variable
class Employee:
	def __init__(self, name, salary):
		self.name = name 
		self.salary = salary
	
	def get_salary(self):
		return self.salary

employee1 = Employee('Nihal', 2000)

#Here as salary is public we can directly access it 
print(f'My name is {employee1.name} and salary is {employee1.salary}.')

#Protected variable
class Employee_1:
	def __init__(self, name, salary):
		self.name = name 
		self._salary = salary
	
	def get_salary(self):
		return self._salary

employee1 = Employee_1('Nihal', 2000)

#Here as salary is protected we accessed it using the method to extract the salary amount  
print(f'My name is {employee1.name} and salary is {employee1.get_salary()}.')

#Here as mentioned below we can also extract it directly _ is just to differentiate 
print(f'My name is {employee1.name} and salary is {employee1._salary}.')


#Private variable
class Employee_2:
	def __init__(self, name, salary):
		self.name = name 
		self.__salary = salary
	
	def get_salary(self):
		return self.__salary

employee1 = Employee_2('Nihal', 2000)

#Here as salary is private we accessed it using the method to extract the salary amount 
#Unlike protected we cannot access it directly through attribute 
print(f'My name is {employee1.name} and salary is {employee1.get_salary()}.')
