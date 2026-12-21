a, b= map(int,input().split())
sum=0
for i in range(a, b+1):
  dem=0
  for k in range(1,i+1):
    if i%k==0:
      dem+=1
  if dem==2:
    sum+=i
print(sum)
  
  