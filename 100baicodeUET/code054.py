a =list(map(int,input().split()))
b = [x for x in a if x < 0 ]
if b:
    print(max(b))
else:
    print("-")