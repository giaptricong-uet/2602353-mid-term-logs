m,n = map(int, input().split())
sum=0
i=2
while m<=i<=n:
  j=2
  while j<i:
    if i%j!=0:
      j+=1
      sum+=1
    else:
      break
print(sum)
































    
    