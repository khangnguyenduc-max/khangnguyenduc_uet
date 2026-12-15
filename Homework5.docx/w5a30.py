def giaithua(a):
    s = 1 
    for i in range(1,a+1):
        s*=i
    return s 
def heso(n,k):
    if k < 0 or k > n:
        return 0 
    return giaithua(n)//giaithua(k)//giaithua(n-k)
