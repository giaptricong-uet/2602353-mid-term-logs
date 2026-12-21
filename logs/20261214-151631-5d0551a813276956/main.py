n=int(input())
i=2
a=2
while i*i<=n:
  if n%i==0:
    a=i
    n=n//i
  else:
    i+=1
if n>1:
  a=n
print(a)
  