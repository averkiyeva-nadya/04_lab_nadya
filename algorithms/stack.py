from .errors import EmptyStackError


class Stack:
    def __init__(self):
        self.l = []

    def push(self, val):
        '''Добавлять элемент в стек'''
        self.l.append(val)

    def pop(self):
        '''Удалить и вернуть верхний элемент стека
        Raises:
            EmptyStackError - если стек пуст'''
        if len(self.l) == 0:
            raise EmptyStackError("Невозможно удалить элемент из пустого стека")
        return self.l.pop(-1)

    def peek(self):
        '''Посмотреть последний элемент без удаления
        Raises:
            EmptyStackError - если стек пуст'''
        if len(self.l) == 0:
            raise EmptyStackError("Невозможно посмотреть последний элемент из пустого стека")
        return self.l[-1]

    def __len__(self):
        '''Определить количество элементов'''
        return len(self.l)

    def __bool__(self):
        '''Проверить, есть ли элементы в стеке'''
        return len(self.l) > 0
