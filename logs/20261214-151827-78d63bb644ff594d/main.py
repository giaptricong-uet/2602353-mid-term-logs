n=int(input())
i=2
dem=0
while i<=n:
  if n%i==0:
    dem+=1
  i+=2
print(dem)