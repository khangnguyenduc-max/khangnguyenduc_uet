#Nhập vào số nguyên dương a, kiểm tra xem a có phải là số hoàn hảo hay không.
#Số hoàn hảo là số có tổng các ước (ước nhỏ hơn nó) bằng chính nó, VD: số 6, 28… 
a = int(input())
divisors = [i for i in range(1, a) if a % i == 0]
print(sum(divisors) == a)