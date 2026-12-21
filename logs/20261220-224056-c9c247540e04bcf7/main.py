n=int(input())
sum=0
if n==1:
  print("Khong ton tai k")
else:
  k=1
  while sum<n:
    for i in range(k+1):
      sum=sum+i
    k+=1
  print(sum)
    