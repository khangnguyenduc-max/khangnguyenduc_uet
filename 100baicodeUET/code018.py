t,n = map(int,input().split())
ngay_trong_thang = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
def nam_nhuan(n):
    if n%400==0 or (n%4==0 and n%100!=0):
        return True
    return False
if nam_nhuan(n):
    ngay_trong_thang[1] = 29
    print(ngay_trong_thang[t-1])
else:
    print(ngay_trong_thang[t-1])