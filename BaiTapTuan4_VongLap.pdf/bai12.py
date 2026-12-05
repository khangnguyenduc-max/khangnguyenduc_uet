# Một người có tài khoản tiết kiệm ở ngân hàng và gửi vào X đồng với lãi suất là
# 0.7% mỗi tháng. Viết chương trình tính số tiền sau N tháng người ấy rút được (cả
# gốc và lãi, bỏ qua phần lẻ thập phân). 
X = int(input())
N = int(input())
for _ in range(N):
    X = X + X * 0.007
print(int(X))