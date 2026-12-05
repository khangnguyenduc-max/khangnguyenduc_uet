#VIết chương trình nhập vào một số tới khi được một số nguyên dương thì thôi.
#Kiểm tra số này có phải là số nguyên tố hay không? 
while True:
    n = int(input("Nhập một số nguyên dương: "))
    if n > 0:
        break

# Kiểm tra xem số n có phải là số nguyên tố không
is_prime = True
if n < 2:
    is_prime = False
else:
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break

if is_prime:
    print(f"{n} là số nguyên tố.")
else:
    print(f"{n} không phải là số nguyên tố.")