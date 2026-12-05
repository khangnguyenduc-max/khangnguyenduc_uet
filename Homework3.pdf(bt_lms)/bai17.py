#  Nhập vào số nguyên dương n, tính tổng các chữ số của n
n = int(input())
total = 0
while n > 0:
    total += n % 10
    n //= 10
print(total)