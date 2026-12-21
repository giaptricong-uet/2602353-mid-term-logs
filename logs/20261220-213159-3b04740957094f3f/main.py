# TODO: Với mỗi x từ 1 đến n, tính số phần tử của dãy Collatz tới 1.
# TODO: Chọn độ dài lớn nhất; nếu hòa, lấy x nhỏ nhất.
# TODO: In x và L, cách nhau một dấu cách.
n=int(input())
dem=1
a=n
while a!=1:
  if n%2==0:
    a=a/2
    dem+=1
  else:
    a=a*3+1
    dem+=1
print(n,dem)