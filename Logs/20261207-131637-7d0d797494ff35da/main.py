def sum_of_digits(n: int) -> int:
    # Add your code here
  i = 0
  while n > 0:
    i += n // 10
    n //= 10
  return i

n = int(input())
print(sum_of_digits(n))