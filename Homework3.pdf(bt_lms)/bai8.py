#Nhập vào số nguyên dương a và b, in toàn bộ ước dương chung của a và b 
a, b = map(int, input().split())
common_divisors = [i for i in range(1, min(a, b) + 1) if a % i == 0 and b % i == 0]
print(common_divisors)