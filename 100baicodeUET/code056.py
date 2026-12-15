import sys
a = list(map(int, sys.stdin.read().split()))
b = sorted(set(a))
if len(b) >= 3:
    print(b[2])
else:
    print("-")