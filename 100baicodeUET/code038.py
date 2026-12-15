k = int(input())
def la_nguyen_to(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True
dem, n = 0, 2
kq = []
while dem < k:
    if la_nguyen_to(n):
        kq.append(str(n))
        dem += 1
    n += 1
print(" ".join(kq))