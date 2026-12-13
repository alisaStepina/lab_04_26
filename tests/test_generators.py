from algo_package.generators import (
    gen_random, gen_sorted, gen_reversed, gen_nearly_sorted, gen_many_duplicates,
)


def test_random_reproducible():
    assert gen_random(50, seed=42) == gen_random(50, seed=42)


def test_random_differs():
    assert gen_random(50, seed=1) != gen_random(50, seed=2)


def test_sorted_reproducible():
    assert gen_sorted(50, seed=42) == gen_sorted(50, seed=42)


def test_sorted_is_sorted():
    a = gen_sorted(100, seed=1)
    for i in range(len(a) - 1):
        assert a[i] <= a[i + 1]


def test_reversed_is_reversed():
    a = gen_reversed(100, seed=1)
    for i in range(len(a) - 1):
        assert a[i] >= a[i + 1]


def test_reversed_reproducible():
    assert gen_reversed(100, seed=42) == gen_reversed(100, seed=42)


def test_nearly_sorted_almost_sorted():
    a = gen_nearly_sorted(100, seed=1)
    sorted_a = sorted(a)
    diffs = 0
    for i in range(len(a)):
        if a[i] != sorted_a[i]:
            diffs += 1
    assert diffs < len(a) // 2


def test_nearly_sorted_reproducible():
    assert gen_nearly_sorted(100, seed=42) == gen_nearly_sorted(100, seed=42)


def test_many_duplicates():
    a = gen_many_duplicates(1000, seed=0)
    assert len(set(a)) < len(a) // 10


def test_many_duplicates_reproducible():
    assert gen_many_duplicates(100, seed=42) == gen_many_duplicates(100, seed=42)


def test_length():
    for gen in [gen_random, gen_sorted, gen_reversed, gen_nearly_sorted, gen_many_duplicates]:
        assert len(gen(37, seed=0)) == 37