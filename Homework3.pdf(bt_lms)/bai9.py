# Nhập vào số nguyên dương a, kiểm tra xem a có phải là số chính phương hay
# không? Số chính phương là số có căn bậc hai là một số nguyên VD: 1, 4, 9, 16, 25…. 
a = int(input())
sqrt_a = a ** 0.5
print(sqrt_a == int(sqrt_a))