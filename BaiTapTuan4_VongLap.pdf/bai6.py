# Nhập hai số nguyên dương a, b (a ≤ b). Hãy tính tổng các số nguyên tố trong đoạn
# [a, b]. Mỗi dòng là một bộ test (a b)."
a,b = map(int, input().split())
total = 0
for n in range(a, b + 1):
    if n < 2:
        continue
    is_prime = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
    if is_prime:
        total += n
print(total)