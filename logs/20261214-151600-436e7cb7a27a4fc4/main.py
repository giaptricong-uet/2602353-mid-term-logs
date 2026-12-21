c=str(input())
if 48<=ord(c)<=57:
  print("DIGIT")
elif 65<=ord(c)<=90:
  print("UPPER")
elif 97<=ord(c)<=122:
  print("LOWER")
else:
  print("OTHER")