a=int(input())
x=0
y=1
fib=0
while fib<a:
  fib=x+y
  x=y
  y=fib
print(fib)