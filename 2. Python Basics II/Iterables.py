#Iterables - can be list, set, tuples, arrays, dictionaries etc.
#It cannot iterate for INT values it will give error 

car = {
    'brand': 'Toyota',
    'model': 'Corolla',
    'year': 2020
}
#it prints the key and value as a tuple for keyword item
for i in car.items():
    print(i)

#it prints the key separately
for i in car.keys():
    print(i)

#it prints the value separately
for i in car.values():
    print(i)

for key, value in car.items():
    print(f"Key: {key}, Value: {value}")