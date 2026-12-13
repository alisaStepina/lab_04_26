"""Сортировки"""


def insertion_sort(arr, key=None):
    """Сортировка вставками"""
    if not isinstance(arr, list):
        raise TypeError("arr должен быть списком")
    if key is None:
        key = lambda x: x
    a = arr[:]
    n = len(a)
    for i in range(1, n):
        x = a[i]
        p = i - 1
        while p != -1 and key(x) < key(a[p]):
            a[p + 1] = a[p]
            p -= 1
        a[p + 1] = x
    return a


def merge_sort(arr, key=None):
    """Сортировка слиянием"""
    if not isinstance(arr, list):
        raise TypeError("arr должен быть списком")
    if key is None:
        key = lambda x: x
    a = arr[:]
    if len(a) <= 1:
        return a
    n = len(a)
    m = n // 2
    left = merge_sort(a[:m], key)
    right = merge_sort(a[m:], key)
    ans = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            ans.append(left[i])
            i += 1
        else:
            ans.append(right[j])
            j += 1
    ans = ans + left[i:]
    ans = ans + right[j:]
    return ans


def quickselect(arr, k, key=None):
    """k-й по величине элемент"""
    if not isinstance(arr, list):
        raise TypeError("arr должен быть списком")
    if not isinstance(k, int):
        raise TypeError("k должен быть целым")
    if len(arr) == 0:
        raise ValueError("пустой список")
    if k < 0 or k >= len(arr):
        raise ValueError("k вне диапазона")
    if key is None:
        key = lambda x: x
    a = arr[:]
    kk = key(a[k])
    left = []
    right = []
    mid = []
    for i in a:
        if key(i) < kk:
            left.append(i)
        elif key(i) > kk:
            right.append(i)
        else:
            mid.append(i)
    if k < len(left):
        return quickselect(left, k, key)
    elif k < len(left) + len(mid):
        return a[k]
    else:
        return quickselect(right, k - len(left) - len(mid), key)