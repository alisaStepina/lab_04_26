"""НОД"""
LIMIT = 900

def gcd_iterative(a, b):
    """НОД итеративно"""
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("a и b должны быть целыми")
    if a < 0 or b < 0:
        raise ValueError("a и b должны быть положительными")
    while b != 0:
        a, b = b, a % b
    return a


def gcd_recursive(a, b):
    """НОД рекурсивно"""
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("a и b должны быть целыми")
    if a < 0 or b < 0:
        raise ValueError("a и b должны быть положительными")
    if max(a, b) > LIMIT:
        raise RecursionError("число слишком большое для рекурсии")
    if b == 0:
        return a
    return gcd_recursive(b, a % b)