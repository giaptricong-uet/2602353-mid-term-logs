def is_isomorphic(a, b):
  for i in range(len(a)):
    for j in range(len(b)):
      dem=0
      if a[i]==b[j]:
        dem+=1
  return dem
a, b = input().split()
print(is_isomorphic(a, b))