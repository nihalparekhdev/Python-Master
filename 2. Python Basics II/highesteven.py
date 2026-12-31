def highest_even(*args):
    even_number = []
    for num in args:
        if num % 2 == 0:
            even_number.append(num)
    return max(even_number)

print(highest_even(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 22, 50, 99))
