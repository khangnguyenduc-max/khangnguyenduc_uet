import math
def goc(a,b,c):
    ba = (a[0] - b[0], a[1] - b[1])
    bc = (c[0] - b[0], c[1] - b[1])
    vohuong = ba[0]*bc[0] + ba[1]*bc[1]
    dodai = (ba[0]**2 + ba[1]**2)**0.5*(bc[0]**2 + bc[1]**2)**0.5
    if dodai == 0:
        return 0
    cos_goc = max(-1.0, min(1.0, vohuong / dodai))
    s = math.acos(cos_goc)
    return math.degrees(s)

