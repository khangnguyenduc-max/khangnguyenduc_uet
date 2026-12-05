# Nhập vào số nguyên dương n, đếm xem n có bao nhiêu chữ số chẵn, bao nhiêu
# chữ số lẻ 
n = int(input())
even_count = 0
odd_count = 0
while n > 0:
    digit = n % 10
    if digit % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
    n //= 10
print(even_count, odd_count)