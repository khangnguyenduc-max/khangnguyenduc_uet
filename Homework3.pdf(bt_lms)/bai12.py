#Nhập số nguyên dương n, Cho S(k) = 1 + 2 + 3 + … + k. Tìm k sao cho S(k)
#lớn nhất nhưng nhỏ hơn n

n = int(input())
s = 0
k = 0
while s < n:
    k += 1
    s += k
print(k-1)