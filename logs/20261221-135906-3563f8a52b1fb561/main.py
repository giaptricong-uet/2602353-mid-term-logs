def classifyNumber(n):
  sum=0
  i=1
  while i<n:
    if n%i==0:
      sum+=i
    i+=1
  if sum==n:
    return 0
  elif sum<n:
    return -1
  else:
    return 1

n = int(input())
print(classifyNumber(n))