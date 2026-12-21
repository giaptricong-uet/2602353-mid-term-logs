so_con, so_chan=map(int,input().split())
x=0
y=so_con-x
while x<=so_con :
  if 2*x+4*y==so_chan:
    print(x, y)
    break
  x+=1
  y-=1
else:
  print("invalid")

  
    
  
