a=list(map(int,input().split()))
k=int(input())
for i in range(k):
  c=a.pop(i)
  a.append(c)
  
   
print(a)