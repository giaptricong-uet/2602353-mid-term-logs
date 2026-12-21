a=tuple(map(int,input().split()))
k=int(input())
for i in range(k):
  a.append(a[i]) 
  
print(a)