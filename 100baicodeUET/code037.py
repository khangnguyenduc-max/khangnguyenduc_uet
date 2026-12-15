t,m=map(int,input().split())
a=t
b=m
while b!=0:
    so_du=a%b
    a=b
    b=so_du
print(int(t/a),int(m/a),sep='/')