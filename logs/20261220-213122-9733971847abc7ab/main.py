# TODO: Với mỗi x từ 1 đến n, tính số phần tử của dãy Collatz tới 1.
# TODO: Chọn độ dài lớn nhất; nếu hòa, lấy x nhỏ nhất.
# TODO: In x và L, cách nhau một dấu cách.
n=int(input())
dem=0
while n!=1:
  if n%2==0:
    n=n/2
    dem+=1
  else:
    n=n*3+1
    dem+=1
print(dem)