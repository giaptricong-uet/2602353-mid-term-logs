def is_isomorphic(a, b):
  for i in range(len(a)):
    for j in range(len(b)):
      if a[i]==b[j]:
        return True
      return False
        
    

a, b = input().split()
print(is_isomorphic(a, b))