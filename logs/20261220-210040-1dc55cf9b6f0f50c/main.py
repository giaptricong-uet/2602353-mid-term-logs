m,n = map(int, input().split())
sum=0
for i in range(m, n+1):
  dem=0
  for j in range(1,i+1):
    if i%j==0:
      dem+=1
    if dem ==2:
      sum+=i
print(sum)































    
    