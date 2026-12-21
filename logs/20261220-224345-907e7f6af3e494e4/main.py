n=int(input())
sum=0
if n==1 or n== 0:
  print("Khong ton tai k")
else:
  k=1
  while k<n:
    for i in range(k+1):
      sum=sum+i
    k+=1
  print(sum)
    