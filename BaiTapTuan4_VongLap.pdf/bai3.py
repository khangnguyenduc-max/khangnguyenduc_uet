#Viết chương trình tính giai thừa của một số nguyên n cho trước (n!=1×2×…×n)
#với 0 < n < 100. 
n = int(input())
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(factorial)