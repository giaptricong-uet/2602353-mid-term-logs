d=eval(input())
k=int(input())
kq={}

for i in d:
  if d[i]>k:
    kq[i]=d[i]
print(kq)