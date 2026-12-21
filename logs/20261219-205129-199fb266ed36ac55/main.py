x, y= map(float,input().split())
r=float(input())
a, b=map(float,input().split())
dk=(x-a)**2+(y-b)**2
if dk==r**2:
  print(f"A({a}, {b}) nam tren duong tron")
elif dk> r**2:
  print(f"A({a}, {b}) nam ngoai duong tron")
else:
  print(f"A({a}, {b}) nam trong duong tron")

  