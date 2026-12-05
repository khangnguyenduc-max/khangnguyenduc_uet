#  Nhập vào số nguyên a, nếu nhập số âm thì yêu cầu nhập lại cho đến khi người
# dùng nhập đúng số dương. Nếu người dùng nhập đúng số dương thì in ra “Bạn nhập
# đúng quy tắc” và dừng chương trình. 

while True:
    n = int(input("Nhập vào số nguyên dương n: "))
    if n > 0:
        print("Bạn nhập đúng quy tắc")
        break