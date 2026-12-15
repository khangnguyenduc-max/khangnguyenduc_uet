n = int(input())
if n <=2:
    print ("-")
else:
    for i in range(1,n+1):
        if i%3 == 0 :
            print(i, end = " ")
