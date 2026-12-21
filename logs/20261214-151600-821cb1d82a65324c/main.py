a=int(input())
if a<=50:
  print(a*1500)
elif a<=100:
  print(50*1500+(a-50)*2000)
else:
  print(50*1500+50*2000+(a-100)*3000)
