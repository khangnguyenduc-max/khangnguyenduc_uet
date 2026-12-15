a = list(map(int,input().split()))
def ngto(n):
    return n > 1 and all(n % i for i in range(2, int(n**0.5)+1))
p = [x for x in a if ngto(x)]
if p:
    print(max(p))
else:
    print("-")