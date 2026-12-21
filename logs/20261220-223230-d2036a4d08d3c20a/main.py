def fib(n):
  if n==0:
    return 0
  elif n==1:
    return 1
  else:
    f1=0
    f2=1
    
    for i in range(2, n+1):
      fib=f1+f2
      f1=f2
      f2=fib
    return fib
n=int(input())
print(fib(n))