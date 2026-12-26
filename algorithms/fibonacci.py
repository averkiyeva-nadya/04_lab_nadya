from .errors import FibonacciError


def iterative_fibonacci(n):
    '''Вычислить число Фибоначчи по индексу итеративно'''
    if not isinstance(n, int) or n < 0:
        raise FibonacciError("Невозможно вывести число с отрицательным индексом")
    if n == 0:
        return 0
    last1 = 0
    last2 = 1
    for i in range(n-1):
        temp = last2
        last2 += last1
        last1 = temp
    return last2


def recursive_fibonacci(n):
    '''Вычислить число Фибоначчи по индексу рекурсивно'''
    if not isinstance(n, int) or n < 0:
        raise FibonacciError("Невозможно вывести число с отрицательным индексом")
    if n == 0:
        return 0
    if n == 1:
        return 1
    else:
        return recursive_fibonacci(n-2)+recursive_fibonacci(n-1)
