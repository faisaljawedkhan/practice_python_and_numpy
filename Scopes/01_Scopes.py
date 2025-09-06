def f1():
    x = 88
    def f2():
        print(x)
    return f2

result = f1()
result()

def chaicoder(num):
    def multiply(x):
        return x ** num
    return multiply

f = chaicoder(2)
g = chaicoder(3)

print(f(3))
print(g(3))