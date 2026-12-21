a=list(map(int,input().split()))
k=int(input())
for i in range(k):
  c=a.pop(0)
  a.append(c)
print(tuple(a))