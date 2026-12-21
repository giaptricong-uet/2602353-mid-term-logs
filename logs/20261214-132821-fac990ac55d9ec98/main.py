a=list(map(int,input().split()))
k=int(input())
for i in range(k):
  a.pop(a[i])
  
print(a)