"""
Модуль с тестами для стека и функции проверки скобок
"""

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.stack import Stack, check_balance


class TestStack:
    """Тесты для класса Stack"""
    
    def test_is_empty_on_new_stack(self):
        """Тест: новый стек должен быть пустым"""
        stack = Stack()
        assert stack.is_empty() == True
        assert stack.size() == 0
    
    def test_push_and_size(self):
        """Тест: добавление элементов увеличивает размер"""
        stack = Stack()
        stack.push(1)
        assert stack.is_empty() == False
        assert stack.size() == 1
        
        stack.push(2)
        stack.push(3)
        assert stack.size() == 3
    
    def test_pop(self):
        """Тест: pop возвращает последний добавленный элемент"""
        stack = Stack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        
        assert stack.pop() == 3
        assert stack.pop() == 2
        assert stack.pop() == 1
        assert stack.is_empty() == True
    
    def test_peek(self):
        """Тест: peek возвращает верхний элемент, не удаляя его"""
        stack = Stack()
        stack.push('a')
        stack.push('b')
        
        assert stack.peek() == 'b'
        assert stack.size() == 2  # размер не изменился
        assert stack.peek() == 'b'  # можно вызвать несколько раз
    
    def test_pop_on_empty_stack(self):
        """Тест: pop на пустом стеке вызывает исключение"""
        stack = Stack()
        try:
            stack.pop()
            assert False, "Ожидалось исключение IndexError"
        except IndexError:
            pass  # ожидаемое поведение
    
    def test_peek_on_empty_stack(self):
        """Тест: peek на пустом стеке вызывает исключение"""
        stack = Stack()
        try:
            stack.peek()
            assert False, "Ожидалось исключение IndexError"
        except IndexError:
            pass


class TestBracketBalance:
    """Тесты для функции проверки сбалансированности скобок"""
    
    def test_balanced_sequences(self):
        """Тест: сбалансированные последовательности"""
        balanced = [
            "(((([{}]))))",
            "[([])((([[[]]])))]{()}",
            "{{[()]}}",
            "()",
            "[]",
            "{}",
            "([])",
            "{[()]}",
            "((()))",
            ""
        ]
        
        for test in balanced:
            result = check_balance(test)
            assert result == "Сбалансированно", f"Ошибка для: {test}"
    
    def test_unbalanced_sequences(self):
        """Тест: несбалансированные последовательности"""
        unbalanced = [
            "}{}",
            "{{[(])]}}",
            "[[{())}]",
            "((",
            "))",
            "([)]",
            "((())",
            "())(",
            "{[}",
            "((((((("
        ]
        
        for test in unbalanced:
            result = check_balance(test)
            assert result == "Несбалансированно", f"Ошибка для: {test}"
    
    def test_only_opening_brackets(self):
        """Тест: только открывающие скобки"""
        assert check_balance("(((") == "Несбалансированно"
        assert check_balance("[[[{") == "Несбалансированно"
    
    def test_only_closing_brackets(self):
        """Тест: только закрывающие скобки"""
        assert check_balance("}}}") == "Несбалансированно"
        assert check_balance("])}") == "Несбалансированно"


def run_all_tests():
    """Запуск всех тестов"""
    test_stack = TestStack()
    test_brackets = TestBracketBalance()
    
    tests = [
        ("Stack.is_empty on new stack", test_stack.test_is_empty_on_new_stack),
        ("Stack.push and size", test_stack.test_push_and_size),
        ("Stack.pop", test_stack.test_pop),
        ("Stack.peek", test_stack.test_peek),
        ("Stack.pop on empty", test_stack.test_pop_on_empty_stack),
        ("Stack.peek on empty", test_stack.test_peek_on_empty_stack),
        ("Balanced sequences", test_brackets.test_balanced_sequences),
        ("Unbalanced sequences", test_brackets.test_unbalanced_sequences),
        ("Only opening brackets", test_brackets.test_only_opening_brackets),
        ("Only closing brackets", test_brackets.test_only_closing_brackets),
    ]
    
    print("=" * 50)
    print("ЗАПУСК ТЕСТОВ")
    print("=" * 50)
    
    passed = 0
    for name, test_func in tests:
        try:
            test_func()
            print(f"✓ {name} - ПРОЙДЕН")
            passed += 1
        except AssertionError as e:
            print(f"✗ {name} - НЕ ПРОЙДЕН")
            if str(e):
                print(f"  Причина: {e}")
        except Exception as e:
            print(f"✗ {name} - ОШИБКА: {e}")
    
    print("=" * 50)
    print(f"РЕЗУЛЬТАТ: {passed}/{len(tests)} тестов пройдено")
    print("=" * 50)


if __name__ == "__main__":
    run_all_tests()