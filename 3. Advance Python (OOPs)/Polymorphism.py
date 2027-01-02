#Compile-time polymorphism is achieved by function overloading and operator overloading.
class Calculator():
	def add(self, *numbers):
		return sum(numbers)

calc = Calculator()
print(calc.add(5,10,12,13,145))
print(calc.add(10,4))


class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cat meows")


animals = [Dog(), Cat(), Animal()]
#Runtime polymorphism
for animal in animals:
    animal.sound()