#Nhập vào số nguyên dương a, in ra tất cả các ước dương của a
a = int(input())
print([i for i in range(1, a + 1) if a % i == 0])