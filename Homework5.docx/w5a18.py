def doixung(x):
    a = str(x)
    return a == a[::-1]
assert(doixung(1) == True)