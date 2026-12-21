memo = {}

def fib(n):
  if n <= 1:
    return n
  for i in range(n):
    if i not in memo:
      memo[n] = fib(n-1)+fib(n-2)
    return memo[n]

j = int(input())
print(fib(j))