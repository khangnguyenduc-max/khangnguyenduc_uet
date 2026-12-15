n = int(input())
if n >= 31:
    t = 1*12000 + 29*10000 + (n-30)*9000
elif n >= 2:
    t = 1*12000 + (n-1)*10000
else:
    t= 12000
print (t)