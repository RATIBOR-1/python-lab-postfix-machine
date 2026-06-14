from structures.node import Node


class Stack:
    """
    Собственная реализация стека на односвязном списке.
    """

    def __init__(self):
        self._top = None
        self._size = 0

    def push(self, value):
        """
        Помещает элемент в стек.
        """
        node = Node(value)
        node.next = self._top
        self._top = node
        self._size += 1

    def pop(self):
        """
        Извлекает верхний элемент стека.
        """
        if self.is_empty():
            raise IndexError('Стек пуст.')

        value = self._top.value
        self._top = self._top.next
        self._size -= 1

        return value

    def peek(self):
        """
        Возвращает верхний элемент.
        """
        if self.is_empty():
            raise IndexError('Стек пуст.')

        return self._top.value

    def is_empty(self):
        """
        Проверяет пустоту стека.
        """
        return self._top is None

    def size(self):
        """
        Возвращает размер стека.
        """
        return self._size