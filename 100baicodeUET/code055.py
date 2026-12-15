a = list(map(int,input().split()))
m = max(a)
b = [x for x in a if x < m]
if b:
    print(max(b))
else:
    print("-")
