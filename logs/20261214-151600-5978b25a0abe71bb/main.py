a=float(input())
if a%1<0.5:
  if a%1==0:
    print(int(a//1),int(a//1),int(a//1))
  else:
    print(int(a//1+1),int(a//1),int(a//1))
else:
  print(int(a//1+1),int(a//1),int(a//1))
  
