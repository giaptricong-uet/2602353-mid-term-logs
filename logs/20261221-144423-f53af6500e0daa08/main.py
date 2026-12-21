def is_isomorphic(a, b):
  for i in range(len(a)):
    for j in range(len(b)):
      if a[i]!=b[j]:
        return False
      else:
        dem=0
  for i in range(len(a)):
    for j in range(len(b)):
      if a[i]==b[j]:
        dem+=1
  if dem >1:
    return False
  else:
    return True
a, b = input().split()
print(is_isomorphic(a, b))