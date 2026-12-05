#Nhập vào số nguyên dương n, đếm xem n có bao nhiêu chữ số là số nguyên tố.
n = int(input())
count = 0
while n > 0:
    digit = n % 10
    if digit in [2, 3, 5, 7]:
        count += 1
    n //= 10
print(count)