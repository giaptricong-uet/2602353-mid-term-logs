n=int(input())
if n<=0:
  print("Nhap so nguyen duong")
else:
  a=0
  b=1
  fib=0
  i=0
  while fib<=n:
    fib=a+b
    a=b
    b=fib
    i+=1
  print(fib, i)
  
