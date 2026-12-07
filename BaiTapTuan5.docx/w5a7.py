def cacul(a,b,operat):
    if operat == '+':
        da =  a + b
    elif operat == '-':
        da =  a - b
    elif operat == '*':
        da = a * b
    elif operat == '/':
        if b != 0:
            da = a / b
        else:
            return "không chia được cho 0 "
    return f"{da:.2f}"