a = input().split()
b = {}
for i in range(0,len(a),2):
   b[a[i+1]] = a[i]
print(b)
  