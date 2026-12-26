from .errors import SortTypeError


def bubble(arr: list[int]):
    '''Сортирует список пузырьками'''
    if not isinstance(arr, list):
        raise SortTypeError("Ожидается список")
    for x in arr:
        if not isinstance(x, int):
            raise SortTypeError("Все элементы должны быть целыми числами")

    s = 0
    while True:
        f = 0
        for j in range(len(arr)-1-s):
            if arr[j] > arr[j+1]:
                temp = arr[j]
                arr[j] = arr[j+1]
                arr[j+1] = temp
                f = 1
        if f == 0:
            return arr
        s += 1
