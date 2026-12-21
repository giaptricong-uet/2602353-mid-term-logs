a=int(input())
if a<0:
  print("Nhap so nguyen duong")\
else:
  x=0
  y=1
  fib=0
  
  while fib<a:
    fib=x+y
    x=y
    y=fib
    
  print(i,fib)