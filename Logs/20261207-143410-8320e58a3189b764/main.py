def fib(n: int) -> int:
    # Add your code here
  a = 0
  b = 1
  for n in range(1, n + 1):
    c = a + b
    a, b = b, c
  return c

n = int(input())
print(fib(n))