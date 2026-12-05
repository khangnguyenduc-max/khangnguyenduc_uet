# Cho hai số m và n là hai số nguyên dương nhập từ bàn phím. Viết chương trình
# tìm ước chung lớn nhất của hai số m và n.
m = int(input())
n = int(input())
while n != 0:
    m, n = n, m % n
print(m)