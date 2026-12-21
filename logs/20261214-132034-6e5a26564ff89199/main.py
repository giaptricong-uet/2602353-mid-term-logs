a=list(map(int,input().split()))
b=[]
sum=0
for i in range(len(a)-1):
  sum+=a[i]
  b.append(sum)
print(b)