n=int(input())
dem=0
for i in range(n):
  day=int(input())
  if day==42:
    dem+=1
if dem>0:
  print( "I′ve found the meaning of life!")
else:
  print("It′s a joke!")