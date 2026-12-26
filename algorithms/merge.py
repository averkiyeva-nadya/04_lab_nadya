from .errors import SortTypeError


def merge_two(a: list, b: list):
    '''Объединяет в порядке возрастания элементы двух списков'''
    res = []
    ia = 0
    ib = 0
    for i in range(len(a)+len(b)):
        if ia >= len(a):
            res.extend(b[ib:])
            break
        if ib >= len(b):
            res.extend(a[ia:])
            break
        if a[ia] < b[ib]:
            res.append(a[ia])
            ia += 1
        else:
            res.append(b[ib])
            ib += 1
    return res

def merge_result(arr: list[int]):
    '''Сохраняет исходный список'''
    if not isinstance(arr, list):
        raise SortTypeError("Ожидается список")
    lenl = len(arr)
    if lenl == 1 and not isinstance(arr[0], int):
        raise SortTypeError("Все элементы должны быть целыми числами")
    if lenl <= 1:
        return arr
    else:
        return merge_two(merge_result(arr[:lenl//2]), merge_result(arr[lenl//2:]))
