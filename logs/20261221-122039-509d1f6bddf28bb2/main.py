def ham(a, k):
  for i in range(len(a)):
    if a[i]==k:
      return i + 1
    return -1
a= list(map(int,input().split()))
k=int(input())
print(ham(a, k))