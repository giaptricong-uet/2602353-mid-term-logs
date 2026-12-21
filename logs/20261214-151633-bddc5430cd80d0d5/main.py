m,n=map(int, input().split())
a = 1
sum = 0
while a < m:
    if m % a == 0:
        sum = sum + a
    a += 1              

if sum == n:            
    b = 1
    tong = 0
    while b < n:
        if n % b == 0:  
            tong = tong + b
        b += 1         
    if tong == m:
        print("true")
    else:
        print("false")  
else:
    print("false")