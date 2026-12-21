def fib(n):
  if n==1:
    return 1
  elif n==0:
    return 0
  elif n>1:
    a=0
    b=1
    i=2
    fib=0
    while i<=n:
      fib=a+b
      a=b
      b=fib
      i+=1
    return fib

n = int(input().strip())
print(fib(n))