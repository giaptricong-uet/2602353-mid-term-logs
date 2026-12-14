a = input().split()
kq = {}
for i in a:
    x = i.split(":")
    k = x[0]
    v = x[1]
    if k in kq:
        kq[k].append(v)
    else:
        kq[k] = [v]
print(kq)