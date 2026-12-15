n = int(input())
dem5 = 0
dem2 = 0
dem1 = 0
while n // 5000 != 0:
    dem5+=1
    n = n-5000
while n // 2000 != 0:
    dem2+=1
    n=n-2000
while n // 1000 != 0:
    dem1+=1
    n=n-1000
print(dem5,dem2,dem1)