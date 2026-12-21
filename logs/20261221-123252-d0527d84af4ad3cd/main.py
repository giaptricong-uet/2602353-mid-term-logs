memo = {}

def fib(n):
  if n <= 1:
    return n
  
  if n not in memo:
    memo[n] = fib(n-1)+fib(n-2)
  return memo[n]

n = int(input())
print(fib(n))