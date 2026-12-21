n=int(input())
k=1
sum=0
while sum+k<n:
  sum=sum+k
  k+=1
k=k-1
if k==0 or k==1:
  print("Khong ton tai k")
else:
  print(k, sum)