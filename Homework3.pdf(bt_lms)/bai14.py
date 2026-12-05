#Nhập vào một dãy số nguyên, dừng nhập khi người dùng nhập -1. Sau khi nhập
#xong, in số lớn nhất, số nhỏ nhất trong những số vừa nhập. KHÔNG ĐƯỢC dùng mảng
best = float('-inf')
while True:
    n = int(input())
    if n == -1:
        break
    best = max(best, n)
print(best)
