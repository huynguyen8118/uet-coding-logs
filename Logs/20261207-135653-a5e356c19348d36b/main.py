def index_of_k(arr, k) -> int:
    # Add your code here
  i = len(arr)
  for a in range(0, i - 1):
    if arr[i] == k:
      return i
    return -1

if __name__ ==  "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print(index_of_k(arr, k))