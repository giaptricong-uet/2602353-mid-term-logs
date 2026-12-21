n= int(input())
if n<=0:
  n=int(input("Nhập lại:"))
buoc=0
while str(n)!= str(n)[::-1]:
  dao_lai= int(str(n)[::-1])
  n=n+dao_lai
  buoc+=1
print(buoc,   n)