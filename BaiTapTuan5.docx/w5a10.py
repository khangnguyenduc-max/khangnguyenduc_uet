def dangcau(a,b):
    x ={}
    y ={}
    for i in range(len(a)):
        c1 =a[i]
        c2= b[i]
        if c1 in x and x[c1] != c2:
            return False
        if c2 in y and y[c2] != c1:
            return False
        x[c1] = c2
        y[c2] = c1
    return True 
def dangcau(a,b):
    return len(set(a)) == len(set(b)) == len(set(zip(a,b)))#zip() là hàm ghép cặp các phần tử ở vị trí tương ứng của a và b 
