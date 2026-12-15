a,b,c = map(int,input().split())
p = (a+b+c)/2
s = (p*(p-a)*(p-b)*(p-c))**0.5
print(f"{(a*b*c)/(4*s):.3f}")