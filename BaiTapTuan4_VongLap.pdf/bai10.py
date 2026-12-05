#Nhập vào số nguyên dương n. Tìm số x trong [1, n] có độ dài dãy Collatz lớn nhất
#và in ra x cùng độ dài dãy tương ứng (x L). Nếu có nhiều số cùng độ dài, chọn số
#nhỏ nhất." 
n = int(input())
def collatz_length(x):
    length = 1
    while x != 1:
        if x % 2 == 0:
            x = x // 2 
        else:
            x = 3 * x + 1
        length += 1
    return length

max_length = 1
best_x = 1
for x in range(1, n + 1):
    length = collatz_length(x)
    if length > max_length:
        max_length = length
        best_x = x 
print(best_x, max_length)