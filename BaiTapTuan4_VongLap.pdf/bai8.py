#Nhập số nguyên dương n. Lặp lại phép toán n = n + reverse(n) cho đến khi n là số
#đối xứng (palindrome). In ra số bước và giá trị palindrome thu được.
def reverse(n):
    return int(str(n)[::-1])

n = int(input())
steps = 0
while str(n) != str(n)[::-1]:
    n = n + reverse(n)
    steps += 1
print(steps, n)