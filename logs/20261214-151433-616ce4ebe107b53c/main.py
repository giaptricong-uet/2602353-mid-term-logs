a, b= map(int,input().split())
sum=0
for i in rang(a,b+1):
  for k in i:
    if i%k==0:
      break
    else:
      sum+=i
print(sum)
      
  
  