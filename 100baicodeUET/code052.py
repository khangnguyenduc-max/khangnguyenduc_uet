a = list(map(int,input().split()))
def nguyen_to(n):
    return n > 1 and all(n % i for i in range(2 , int(n**0.5)+1))
nguyento = [x for x in a if nguyen_to(x)]
if nguyento:
    print(f"{sum(nguyento)/len(nguyento):.2f}")
else:
    print("-")