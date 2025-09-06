def even_generators(limit):
    for i in range(2, limit+1, 2):
        yield i

for num in even_generators(10):
    print(num)

