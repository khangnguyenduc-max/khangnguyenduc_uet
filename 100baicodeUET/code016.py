a,b = map(float,input().split())
c = (a + b*2)/3
print(f"{c:.1f}")
if c >= 8:
    print("Gioi")
elif c >= 6.5:
    print("Kha")
elif c >=5:
    print("Trung binh")
elif c >= 3.5:
    print("Yeu")
else:
    print("Kem")