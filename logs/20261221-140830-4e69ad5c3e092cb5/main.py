
def ham(n):
  for x in range(1,n+1):
    for y in range(1,n+1):
      if (x+y)*(x-y)==n:      
        return YES  
      else:
        return NO
n=int(input())
  