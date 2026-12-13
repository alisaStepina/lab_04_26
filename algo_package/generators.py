"""Генераторы наборов чисел"""

import random


def gen_random(n, seed=None):
    """Случайные числа"""
    rng = random.Random(seed)
    return [rng.randint(0, 10 * n) for i in range(n)]


def gen_sorted(n, seed=None):
    """Отсортированные по возрастанию"""
    a = gen_random(n, seed)
    a.sort()
    return a


def gen_reversed(n, seed=None):
    """По убыванию"""
    a = gen_sorted(n, seed)
    a.reverse()
    return a


def gen_nearly_sorted(n, seed=None):
    """Почти отсортированные"""
    a = gen_sorted(n, seed)
    rng = random.Random(seed)
    swaps = max(1, n // 20)
    for x in range(swaps):
        i = rng.randrange(n)
        j = rng.randrange(n)
        a[i], a[j] = a[j], a[i]
    return a


def gen_many_duplicates(n, seed=None):
    """Много дубликатов"""
    rng = random.Random(seed)
    return [rng.randint(0, 5) for i in range(n)]