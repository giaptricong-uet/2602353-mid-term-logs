def fib(n):
  if n<=1:
    return n
  else:
    a=0
    b=1
    i=1
    while i<n:
      fib=a+b
      a=b
      b=fib
      i+=1
    return fib
n = int(input())
print(fib(n))