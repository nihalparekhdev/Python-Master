#Class Methods
# It is defined using the @classmethod decorator and receives the 
# class as its first argument, conventionally named cls. 
# It is commonly used to access or modify class variables and create alternative constructors.

class Employee:
    def __init__(self, name, department):
        self.name = name
        self.department = department

    @classmethod
    def from_string(cls, data):
        name, department = data.split(",")
        return cls(name, department)

emp = Employee.from_string("Alex,Engineering")

print(emp.name)
print(emp.department)


# It is defined using the @staticmethod decorator.
#  It does not receive self or cls automatically and works like a regular function placed inside a class.
#  It is useful for utility functions that are logically related to a class but do not depend on instance or class data.

class Employee:
    @staticmethod
    def is_valid_department(department):
        return department in ["HR", "Engineering", "Sales"]

print(Employee.is_valid_department("Engineering"))
print(Employee.is_valid_department("Finance"))

