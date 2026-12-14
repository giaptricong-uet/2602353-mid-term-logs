t = tuple(map(int, input().split()))
k = int(input())
if len(t) > 0:
    k = k % len(t)
    kq = t[k:] + t[:k]
else:
    kq = ()
print(kq)