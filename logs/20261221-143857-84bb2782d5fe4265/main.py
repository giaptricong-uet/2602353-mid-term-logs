def is_isomorphic(a, b):
  for i in range(len(a)):
    if a[i]==b[i]:
      return True
    else:
      return False
a, b = input().split()
print(is_isomorphic(a, b))