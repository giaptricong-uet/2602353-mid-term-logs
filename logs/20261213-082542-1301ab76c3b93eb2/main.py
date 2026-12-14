num=list(map(int,input().split()))
d={}

for i in num:
    if i in d:
        d[i]+=1
    else:
        d[i]=1

max_c=0
kq=num[0]

for k in d:
    if d[k]>max_c:
        max_c=d[k]
        kq=k
    elif d[k]==max_c and k<kq:
        kq=k

print(kq)