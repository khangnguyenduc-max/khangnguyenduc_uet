n = int(input())
a = list(map(int, input().split()))
chan = [x for x in a if x % 2 == 0]
print(sum(chan) if chan else "-")