def khac(x):
    lst = []
    for i in str(x):
        if i not in lst:
            lst.append(i)
        else:
            return False
    return True

def khac1(x): # cách này kiểm tra đôi 1 khác nhau gọn hơn
    s = str(x)
    return len(set(s)) == len(s)

def sum_1_to_n(n):
    if n <= 0 :
        return 0 
    s = 0
    for x in range(1,n+1):
        if khac(x):
            s+=x
    return s 
