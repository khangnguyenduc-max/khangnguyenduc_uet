def  is_one_product_of_others(a, b, c):
    return a == b*c or b == a*c or c == a*b
