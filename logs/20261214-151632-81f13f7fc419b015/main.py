password= input()
hoa=0
thuong=0
so=0

for i in password:
  if 'A'<= i<='Z':
    hoa+=1
  elif 'a'<= i<='z':
    thuong+=1
  elif '0'<= i<='9':
    so+=1

if len(password)>=8 and hoa >=1 and thuong>=1 and so >=1 :
  print("Valid")
else:
  print("Invalid")
