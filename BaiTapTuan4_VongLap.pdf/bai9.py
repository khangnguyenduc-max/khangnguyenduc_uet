# Nhập vào số nguyên dương n. In ra tất cả các số chính phương ≤ n có các chữ số
# đôi một khác nhau (in theo thứ tự tăng dần, cùng hàng, cách nhau bởi một dấu
# cách). Nếu không có, in ra (no number).
n = int(input())
ds = []
for i in range(1, int(n**0.5) + 1):
    square = i * i
    if square > n:
        break
    digits = str(square)
    if len(digits) == len(set(digits)):
        ds.append(square)
if ds:
    print(*ds)
else:
    print("no number")