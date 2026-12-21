a=int(input())
b=int(input())
c=int(input())
d=int(input())
if a-b>0 and a-c>0 and a-d>0:
  print(a)
elif b-a>0 and b-c>0 and b-d>0:
  print(b)
elif c-a>0 and c-b>0 and c-d>0:
  print(c)
else:
  print(d)