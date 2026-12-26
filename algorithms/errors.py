class FibonacciError(ValueError):
    """Неверный индекс числа Фибоначчи."""


class SizeTypeError(TypeError):
    """Размер списка не является целым числом."""


class NegativeSizeError(ValueError):
    """Размер списка отрицательный."""


class EmptyStackError(ValueError):
    """Попытка получить элемент пустого стека."""


class SortTypeError(TypeError):
    """Для сортировки нужен список целых чисел."""
