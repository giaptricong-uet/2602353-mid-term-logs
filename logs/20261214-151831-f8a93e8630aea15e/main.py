a= input()
b=""
d = len(a)
for i in range(d-1, -1, -1):
       b+= a[i]
dem = 0 
d = d//2
for i in range(0,d):
    if a[i] != b[i] :
        dem+=1

if dem == 0:
  print("perfect")
elif dem == 1:
  print("good")
else :
  print("bad")