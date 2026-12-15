m,n=map(int,input().split())
s=0
t=0
for i in range(m,n+1):
 if i%3==0 or i%5==0:
  s+=1
 if i%2==0:
   t+=i
print(s,t,sep=' ')