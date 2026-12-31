class Cat:
    species = 'mammal'

    def __init__(self, name, age):
        self.name = name
        self.age = age

cat1 = Cat('Meow', 12)
cat2 = Cat('Raw', 16)
cat3 = Cat('Kettle', 13)

def oldest_cat(*args):
  return max(args)

print(f'Oldest cat is of {oldest_cat(cat1.age, cat2.age,cat3.age)} years.')