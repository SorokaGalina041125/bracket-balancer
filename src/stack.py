"""
Модуль для работы со стеком и проверки сбалансированности скобок
"""

class Stack:
    """Реализация стека на списке"""
    
    def __init__(self):
        """Инициализация пустого стека"""
        self._items = []
    
    def is_empty(self):
        """Проверка стека на пустоту"""
        return len(self._items) == 0
    
    def push(self, item):
        """Добавляет элемент на вершину стека"""
        self._items.append(item)
    
    def pop(self):
        """Удаляет и возвращает верхний элемент стека"""
        if not self.is_empty():
            return self._items.pop()
        raise IndexError("Стек пуст, нельзя выполнить pop")
    
    def peek(self):
        """Возвращает верхний элемент без удаления"""
        if not self.is_empty():
            return self._items[-1]
        raise IndexError("Стек пуст, нельзя выполнить peek")
    
    def size(self):
        """Возвращает количество элементов в стеке"""
        return len(self._items)


def check_balance(brackets_string):
    """
    Проверяет, сбалансированы ли скобки в строке.
    
    Args:
        brackets_string (str): Строка со скобками для проверки
        
    Returns:
        str: "Сбалансированно" или "Несбалансированно"
    """
    brackets_map = {')': '(', ']': '[', '}': '{'}
    opening_brackets = set(brackets_map.values())
    stack = Stack()
    
    for char in brackets_string:
        if char in opening_brackets:
            stack.push(char)
        elif char in brackets_map:
            if stack.is_empty():
                return "Несбалансированно"
            
            top_bracket = stack.pop()
            if top_bracket != brackets_map[char]:
                return "Несбалансированно"
    
    if stack.is_empty():
        return "Сбалансированно"
    else:
        return "Несбалансированно"