n=input().lower()
dao=""
for i in n:
  dao=i+ dao
if n == dao:
  print("Yes")
else:
  print("No")