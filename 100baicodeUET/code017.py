t = int(input())
thang = (2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 1)
if t in thang[0:3]:
    print("Mua Xuan")
elif t in thang[3:6]:
    print("Mua He")
elif t in thang[6:9]:
    print("Mua Thu")
else:
    print("Mua Dong")