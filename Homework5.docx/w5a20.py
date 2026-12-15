def detect_number_type(s):
    if type(s) ==  int:
        return "int"
    if type(s) == float:
        return "float"
    return "neither"
