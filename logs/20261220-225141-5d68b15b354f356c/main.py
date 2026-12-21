n=int(input())
sum=0
if n==1 or n== 0:
  print("Khong ton tai k")
else:
  k=3
  while sum<n:
    sum+=k
    k+=1
    
  print(f"{k} {sum}")
      
  