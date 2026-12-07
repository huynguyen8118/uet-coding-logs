def index_of_k(arr, k) -> int:
    # Add your code here
  i = lens(arr)
  for i in range(0, arr[i]):
    if arr[i] == k:
      return i
    else:
      return -1

if __name__ ==  "__main__":
    arr = list(map(int, input().split()))
    k = int(input())
    print (index_of_k(arr, k))