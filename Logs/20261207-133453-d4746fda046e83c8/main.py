def is_isomorphic(a: str, b: str) -> bool:
    # Add your code here
  for i in range(0, len(a)):
    if a.index(a[i]) != b.index(b[i]):
      return False
  return True

a, b = input().split()
print(is_isomorphic(a, b))