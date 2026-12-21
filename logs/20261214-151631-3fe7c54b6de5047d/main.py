n=int(input())
i=1
while i*i<n:
  a=str(i*i)
  if len (a)== len(set(a)):
    print(i*i, end=" ")
  i+=1
