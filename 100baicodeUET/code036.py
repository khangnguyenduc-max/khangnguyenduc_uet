a,b=map(int,input().split())
while b!=0:
    so_du=a%b
    a=b
    b=so_du
print(a)