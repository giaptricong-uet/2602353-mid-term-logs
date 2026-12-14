a=input().split()
kq={}
for i in a:
    if i in kq:
        kq[i]+=1
    else:
        kq[i]=1
print(kq)