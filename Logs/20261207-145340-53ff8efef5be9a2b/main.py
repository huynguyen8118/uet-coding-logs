def uses_only(word: str, available: str) -> bool:
    # Add your code here
  for i in range(len(word)):
    if len(word) == len(available):
      return 

def uses_all(word: str, required: str) -> bool:
    # Add your code here

word = input()
letters = input()
print(uses_only(word, letters))
print(uses_all(word, letters))