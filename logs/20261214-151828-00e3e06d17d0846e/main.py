# TODO: Với mỗi x từ 1 đến n, tính số phần tử của dãy Collatz tới 1.
# TODO: Chọn độ dài lớn nhất; nếu hòa, lấy x nhỏ nhất.
# TODO: In x và L, cách nhau một dấu cách.
n=int(input())
if n<=0:
  n=int(input())
else:
  res_x=1
  max_dem=0
  for x in range(1, n+1):
    i=x
    dem = 1
    while i!=1:
      if i%2==0:
        i=i//2
      else:
        i=3*i+1
      dem= dem+1
    if dem> max_dem:
      max_dem= dem 
      res_x=x
  print( res_x, max_dem)
    