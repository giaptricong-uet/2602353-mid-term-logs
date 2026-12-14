a, b, c=map(int,input().split())
if a<0 or b<0 or c<0:
  print("khong hop le")
elif a+b>c and a+c>b and b+c>a:
  if a==b==c:
    print("Tam giac deu")
  elif (a==b and a==c and b!=c) or (b==c and b==a and c!=a) or (c==a and c==b and a!=b):
    print("Tam giac can")
  else: 
    print("Tam giac thuong")
else: 
  print("Khong phai tam giac")