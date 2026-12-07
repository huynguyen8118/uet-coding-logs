def is_perfect_number(x:int) -> bool:
    # Add your code here
  if x <= 1:
    return False
  total = 1
  i = 2
  while i * i <= x:
    if x % i == 0:
      total += i
      if i != x // i:
        total += x // i
    i += 1
  return total == x

x = int(input())
print(is_perfect_number(x))