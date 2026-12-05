# Hai số nguyên dương tạo thành một cặp số thân thiết khi chúng tuân theo quy luật:
# Số này bằng tổng tất cả các ước của số kia (trừ chính nó) và ngược lại.
# Ví dụ 220 và 284 là một cặp số thân thiết
# 220 ngoài chính nó ra, nó còn có 11 ước số khác là: 1, 2, 4, 5, 10, 11, 20, 44, 55,
# 110. Tổng của 11 ước này cho chúng ta 284
# 284 ngoài bản thân nó, còn có 5 ước số khác là: 1, 2, 4, 71, 142. Tổng của chúng
# vừa đúng bằng 220
# Nhập hai số từ bàn phím và kiểm tra xem chúng có phải là cặp số thân thiết không.
# Nếu có, in ra màn hình "true", ngược lại, in ra "false" 
a = int(input())
b = int(input())   
def sum_of_divisors(n):
    total = 0
    for i in range(1, n):
        if n % i == 0:
            total += i
    return total
if sum_of_divisors(a) == b and sum_of_divisors(b) == a:
    print("true")
else:
    print("false")