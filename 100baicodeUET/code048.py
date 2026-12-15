n = int(input())
a = list(map(int, input().split()))
chia5 = [x for x in a if x % 5 == 0]
if chia5:
    print(*chia5)
else:
    print("-")
print(sum(chia5))