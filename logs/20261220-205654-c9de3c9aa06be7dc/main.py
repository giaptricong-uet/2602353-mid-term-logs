m,n = map(int, input().split())
sum=0
i=m
while i<=n:
  dem=0
  j=1
  while j<=i:
    if i%j==0:
      dem+=1
    j+=i
  if dem==2:
    sum+=i
  i+=1
print(sum)
    































    
    