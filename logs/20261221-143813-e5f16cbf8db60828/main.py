def is_isomorphic(a, b):
  for i in range(len(a)):
    if a[i]==b[i]:
      return True
    
a, b = input().split()
print(is_isomorphic(a, b))