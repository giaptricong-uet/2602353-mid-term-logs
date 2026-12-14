a, b= map(int,input().split())
if a>b:
  print("404")
else:
  sum=0
  for i in range(a, b-1, 1):
    sum+=i
  print(sum)
