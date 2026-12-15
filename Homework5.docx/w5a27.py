def check(n):
    dem = 0
    for i in n:
        for c in str(abs(i)):
            if c != '0':
                dem+=1
    return dem
