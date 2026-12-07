def divide_with_remainder(dividend, divisor):
    if divisor == 0 :
        return "ko chia được cho 0 "
    q = dividend // divisor 
    r = dividend % divisor 
    return q,r
