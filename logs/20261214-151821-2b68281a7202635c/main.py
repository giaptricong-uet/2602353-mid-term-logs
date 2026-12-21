m,n = map(int, input().split())
sum=0
a=2
while m<=a<=n:
  i=1
  tong=0
  while a%i==0 and i<a:
    tong=tong+i
  i+=1
  if tong==1:
    sum=sum+a
a+=1
print(sum)
  
































    
    