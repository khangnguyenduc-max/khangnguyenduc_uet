#Nhập vào số nguyên dương A, tìm n nhỏ nhất sao cho
#1 + 1/2 + 1/3 + 1/4 + ... + 1/n > A 

a = int(input())
s = 0
n = 0
while s <= a:
    n += 1
    s += 1/n
print(n)