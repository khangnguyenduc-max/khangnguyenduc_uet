# Nhập vào số nguyên dương n, đếm xem n có bao nhiêu chữ số. Làm bằng nhiều
# cách nhất có thể, ko dùng mảng. 
n = int(input())
count = 0
while n > 0:
    count += 1
    n //= 10
print(count)