import random

from .errors import NegativeSizeError, SizeTypeError


def generate_random(n, seed=None):
    '''Генератор случайного списка'''
    if not isinstance(n, int):
        raise SizeTypeError("Размер списка должен быть целым числом")
    if n < 0:
        raise NegativeSizeError("Размер списка не может быть отрицательным")

    r = random.Random(seed)
    res = []
    for i in range(n):
        res.append(r.randint(-1000, 1000))
    return res


def generate_sorted(n, seed=None):
    '''Генератор отсортированного по возрастанию списка'''
    res = generate_random(n, seed)
    return sorted(res)


def generate_reversed(n, seed=None):
    '''Генератор отсортированного по убыванию списка'''
    res = generate_sorted(n, seed)
    return res[::-1]


def generate_nearly_sorted(n, seed=None):
    '''Генератор почти отсортированного по возрастанию списка'''
    res = generate_sorted(n, seed)
    for i in range(1, n):
        if res[i] != res[i-1]:
            temp = res[i]
            res[i] = res[i-1]
            res[i-1] = temp
            break
    return res


def generate_duplicates(n, seed=None):
    '''Генератор списка с дубликатами'''
    if not isinstance(n, int):
        raise SizeTypeError("Размер списка должен быть целым числом")
    if n < 0:
        raise NegativeSizeError("Размер списка не может быть отрицательным")

    rng = random.Random(seed)
    res = []
    for i in range(n):
        res.append(rng.randint(1, 5))
    return res
