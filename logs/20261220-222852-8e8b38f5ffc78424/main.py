def fib(n):
  f1=0
  f2=1
  i=1
  while i<=n:
    fib=f1+f2
    f1=f2
    f2=fib
    i+=1
  return fib
n=int(input())
print(fib(n))