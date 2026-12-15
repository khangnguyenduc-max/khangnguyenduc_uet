def armstrong(x):
    k = len(str(x))
    ds = []
    n = x
    while x > 0:
        c = (x%10)**k
        x//=10
        ds.append(c)
    return sum(ds) == n
def armstrong(x):
    k  = len(str(x))
    return sum(int(c)**k for c in str(x)) == x

