def sum(n):
  tong=0
  while n>0:
    tong += n%10
    n=n//10
  return tong
n=int(input())
print(sum(n))