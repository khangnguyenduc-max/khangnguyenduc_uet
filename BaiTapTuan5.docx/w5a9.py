def total(n):
    s = 0 
    while n > 0 :
        s = s + n % 10
        n//=10
    return s 
def total(n):
    return sum(int(c) for c in str(n))
# đổi n thành chuỗi để duyệt từng thành phần rồi chuyển về số nguyên để cộng