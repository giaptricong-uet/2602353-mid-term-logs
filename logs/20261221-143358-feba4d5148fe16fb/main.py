def is_isomorphic(a, b):
  for i in range(len(a)):
    for j in range(len(b)):
      dem=0
      i=0
      while i<len(a):
        if a[i]==b[j]:
          dem+=1
        i+=1
  if dem>1:
    return False
  else:
    return True
a, b = input().split()
print(is_isomorphic(a, b))