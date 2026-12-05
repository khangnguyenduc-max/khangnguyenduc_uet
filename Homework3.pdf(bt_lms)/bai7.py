#Nhập vào số nguyên dương a, đếm số ước dương của a 
a = int(input())
count = sum(1 for i in range(1, a + 1) if a % i == 0)
print(count)