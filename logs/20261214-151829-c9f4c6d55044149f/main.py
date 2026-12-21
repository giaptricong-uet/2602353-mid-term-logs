n=int(input())
if n<=0:
  n=int(input("Nhap so nguyen duong"))
else:
  i=1
  dem=0
  while i<=n:
    if n%i==0:
      dem+=1
    i+=1
  print(dem)
  i=1
  while i<=n:
    if n%i==0:
      print(i, end=" ")
    i+=1
  
   
  