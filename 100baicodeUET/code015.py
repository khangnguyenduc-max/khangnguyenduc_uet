a,b,c = map(int,input().split())
if a>0 and b>0 and c>0 and a+b>c and a+c>b and b+c>a:
    print("Day la 3 canh cua mot tam giac")
    p = (a+b+c)/2
    s = (p*(p-a)*(p-b)*(p-c))**0.5 
    print(f"{a+b+c:.2f} {s:.1f}")
else:
    print("Day khong phai la 3 canh cua mot tam giac")