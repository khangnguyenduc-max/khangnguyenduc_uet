# Viết chương trình Python sử dụng một trong 2 loại vòng lặp for hoặc while để
# tính tổng các số nguyên từ 1 đến n. (n <= 1000) 
n = int(input())
total = 0
for i in range(1, n + 1):
    total += i
print(total)