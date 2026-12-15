import sys
data = list(map(int, sys.stdin.read().split()))
n = data[0]
a = data[1:n + 1]
dem = {}
for x in a:
    dem[x] = dem.get(x, 0) + 1
for gia_tri, so_lan in dem.items():
    print(gia_tri, so_lan)