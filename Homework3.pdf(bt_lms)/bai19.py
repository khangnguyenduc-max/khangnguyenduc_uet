# Dãy số fibonacci là dãy số được định nghĩa như sau: 1, 1, 2, 3, 5, 8, 13,... với số
# kế tiếp sẽ bằng tổng hai số trước đó. Nhập vào số nguyên dương A, hãy tìm số trong
# dãy số fibonacci lớn nhất nhưng không vượt quá A 
A = int(input())
a, b = 1, 1
while b <= A:
    a, b = b, a + b
print(a)