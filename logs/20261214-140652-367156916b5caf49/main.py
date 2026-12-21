a, b= map(int,input().split())
sum=0
if b ==1 :
  print(0)
else:
  for i in range(a,b+1):
    for t in range(2,i):
      if i%t==0:
        break
    else:
      sum+=i
  print(sum)