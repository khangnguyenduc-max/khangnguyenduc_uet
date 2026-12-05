# Nhập vào một số nguyên dương n, kiểm tra xem n có phải là số dạng 3^k hay
# không
n = int(input())
i = n**(1/3)
print(int(i) if int(i)**3 == n else "không phải số có dạng lập phương")