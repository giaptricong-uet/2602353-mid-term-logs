d1=eval(input())
d2=eval(input())
kq={}

for k in d1:
    kq[k]=d1[k]

for k in d2:
    if k in kq:
        kq[k]+=d2[k]
    else:
        kq[k]=d2[k]

res={}
for k in sorted(kq):
    res[k]=kq[k]

print(res)