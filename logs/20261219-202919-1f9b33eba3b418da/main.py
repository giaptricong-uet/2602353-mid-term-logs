chu_cai=input()
if 'B'<= chu_cai<='Z':
  chu_thuong =chu_cai.lower()
  ma_so=ord(chu_thuong)
  print(chr(ma_so-1))
else:
  print("None")
