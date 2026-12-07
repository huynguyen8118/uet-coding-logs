def factorial(n: int) -> int:
    # Add your code here
  giaithua = 1
  if n < 0:
    return False
  for i in range(1, n + 1):
    giaithua *= i
  return giaithua

n = int(input())
print(factorial(n))