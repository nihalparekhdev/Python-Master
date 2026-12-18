prime_check = 9

for i in range(2, prime_check) :
    if prime_check % i == 0:
        print(f"{prime_check} is not a prime number")
        break
else:
    print(f"{prime_check} is a prime number")