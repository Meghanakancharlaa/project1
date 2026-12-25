scores = [45, 82, 91, 67, 78]
passing = [s for s in scores if s >= 70]
print("Passing scores:", passing)

# 3. Function with a loop (Fibonacci up to n)
def fib(n):
    a, b = 0, 1
    while a < n:
        print(a, end=" ")
        a, b = b, a + b
    print()

fib(100)
