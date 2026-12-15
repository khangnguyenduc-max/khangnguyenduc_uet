a = list(map(int,input().split()))
def nguyen_to(n):
    if n < 2:
        return False
    i = 2 
    while i*i <= n:
        if n % i== 0 :
            return False
        i+=1
    return True
nguyento=[x for x in a if nguyen_to(x)]
if nguyento:
    print(*nguyento)
else:
    print("-")
print(sum(nguyento))