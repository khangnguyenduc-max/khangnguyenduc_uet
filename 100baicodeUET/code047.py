n = int(input())
a = list(map(int, input().split()))
duong = [x for x in a if x > 0]
am = [x for x in a if x < 0]
print(len(duong), len(am))
if duong:
    print(*duong)
else:
    print("-")
if am:
    print(*am)
else:
    print("-")