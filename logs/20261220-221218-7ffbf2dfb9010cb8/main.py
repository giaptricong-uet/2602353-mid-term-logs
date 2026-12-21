# TODO: Với mỗi x từ 1 đến n, tính số phần tử của dãy Collatz tới 1.
# TODO: Chọn độ dài lớn nhất; nếu hòa, lấy x nhỏ nhất.
# TODO: In x và L, cách nhau một dấu cách.
n=int(input())
dem=1
a=n
while a!=1:
  if a%2==0:
    a=a//2
    dem+=1
  else:
    a=a*3+1
    dem+=1
kq=n
for i in range(2,n+1):
  ktra=1
  b=i
  while b!=1:
    if b%2==0:
      b=b//2
      ktra+=1
    else:
      i=i*3+1
      ktra+=1
  if ktra>dem or (ktra ==dem and i<kq):
    dem=ktra
    kq=i
print(kq,dem)