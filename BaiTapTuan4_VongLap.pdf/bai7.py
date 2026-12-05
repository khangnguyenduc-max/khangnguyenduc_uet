#Nhập vào số nguyên dương n (n ≥ 2). Hãy in ra ước số nguyên tố lớn nhất của n.
while True:
    n = int(input())
    if n >= 2:
        break
largest_prime_factor = 1
for i in range(2, n + 1):
    if n % i == 0 and all(i % j != 0 for j in range(2, int(i ** 0.5) + 1)):
        largest_prime_factor = i
print(largest_prime_factor)