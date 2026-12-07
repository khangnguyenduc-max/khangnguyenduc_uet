def hamming(x,y):
    s = 0
    while x > 0 or y > 0:
        if (x % 2) != (y % 2):
            s += 1
        x //= 2
        y //= 2
    return s
def hamming(x, y):
    return bin(x ^ y).count('1')# ^ là phép so bit khác nhau cho ra 1 ngược lại ra  0
#bin() chuyển về nhị phân có tiền tố 0b không ảnh hưởng đến việc đếm số số 1(số bit khác nhau)
