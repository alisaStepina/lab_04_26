"""Стек"""


class EmptyStructureError(Exception):
    """Операция над пустой структурой"""


class Stack:
    """Стек"""

    def __init__(self):
        self.items = []

    def push(self, x):
        """Положить наверх."""
        self.items.append(x)

    def pop(self):
        """Снять верхний элемент"""
        if len(self.items) == 0:
            raise EmptyStructureError("стек пуст")
        return self.items.pop()

    def peek(self):
        """Посмотреть верхний элемент"""
        if len(self.items) == 0:
            raise EmptyStructureError("стек пуст")
        return self.items[-1]

    def __len__(self):
        return len(self.items)

    def __bool__(self):
        return len(self.items) > 0