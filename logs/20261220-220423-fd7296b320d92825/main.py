# TODO: Với mỗi x từ 1 đến n, tính số phần tử của dãy Collatz tới 1.
# TODO: Chọn độ dài lớn nhất; nếu hòa, lấy x nhỏ nhất.
# TODO: In x và L, cách nhau một dấu cách.
n=int(input())
dem=1
a=n
ktra=1
for i in range(2,n+1):
  while i!=1:
    if i%2==0:
      i=i/2
      ktra+=1
    else:
      i=i*3+1
      ktra+=1
while a!=1:
  if a%2==0:
    a=a/2
    dem+=1
  else:
    a=a*3+1
    dem+=1
if ktra>=dem:
  print(int(i,dem))
else:
  print(n,dem)