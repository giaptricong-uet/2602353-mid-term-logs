def fib(n):
  f1=0
  f2=1
  i=0
  while i<=(n-2):
    fib=f1+f2
    a=f2
    b=fib
    i+=1
  return fib
n=int(input())
print(fib(n))