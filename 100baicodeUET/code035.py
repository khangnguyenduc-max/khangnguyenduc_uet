def nguyen_to(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True
m, n = map(int, input().split())
dem = 0
tong = 0
for k in range(m, n + 1):
    if nguyen_to(k):
        dem += 1
        tong += k
if dem == 0:
    print("-")
else:
    print(f"{tong/dem:.2f}")