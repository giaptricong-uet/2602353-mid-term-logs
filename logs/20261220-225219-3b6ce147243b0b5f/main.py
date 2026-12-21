n=int(input())
sum=0
if n==1 or n== 0:
  print("Khong ton tai k")
else:
  k=0
  while sum+(k+1)<n:
    sum+=k
    k+=1
    
  print(f"{k} {sum}")
      
  