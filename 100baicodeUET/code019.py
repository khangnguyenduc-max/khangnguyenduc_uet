n = int(input())
so_nut = 0
while n > 0:
    so_nut += n%10
    n = n//10
print(so_nut%10)
if so_nut%10 == 9:
    print("may man")
else:
    print("chua may man")