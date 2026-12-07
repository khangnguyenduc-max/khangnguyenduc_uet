def hh(n):
    if n == 0:
        return False
    s = 0
    for i in range(1,n):
        if n%i == 0:
            s += i
    return s == n