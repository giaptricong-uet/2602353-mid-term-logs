
n=int(input())
if n<=0:
  print("Nhap lai:")
  n=int(input()
else:
  x=1
  dem=0
  while x<=n:
    y=1
    while y<=n:
      if x**2-y**2==n:
        dem+=1
      y+=1
    x+=1
  if dem >0:
    print("YES")
  else:
    print("NO")
      

  