numbers = 33

is_prime = True

if numbers > 1:
    for i in range(2, numbers):
        if (numbers % i) == 0:
            is_prime = False
            break

print(is_prime)