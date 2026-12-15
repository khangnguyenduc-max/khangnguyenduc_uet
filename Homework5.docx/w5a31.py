def bp(x):
    return x**2
def tongbinh_phuong(n):
    s = 0 
    for i in range(1,n+1):
        s+=bp(i)
    return s 

