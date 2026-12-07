def fib(n: int) -> int:
    # Add your code here
  a = 0
  b = 1
  for n in range(0, n + 1):
    c = a + b
    a, b = b, c
  return a

n = int(input())
print(fib(n))