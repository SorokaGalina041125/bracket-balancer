"""
Главный модуль для интерактивной работы с программой
"""

from src.stack import check_balance


def main():
    """Основная функция программы"""
    print("=" * 50)
    print("ПРОВЕРКА СБАЛАНСИРОВАННОСТИ СКОБОК")
    print("=" * 50)
    print("Поддерживаемые скобки: (), [], {}")
    print("Для выхода введите 'exit' или 'quit'")
    print("-" * 50)
    
    while True:
        user_input = input("\nВведите строку со скобками: ").strip()
        
        if user_input.lower() in ['exit', 'quit', 'выход']:
            print("До свидания!")
            break
        
        if not user_input:
            print("Пустая строка считается сбалансированной? Давайте проверим...")
        
        result = check_balance(user_input)
        print(f"Результат: {result}")
        
        # Дополнительная информация для наглядности
        if result == "Сбалансированно":
            print("✓ Все скобки расставлены правильно!")
        else:
            print("✗ Нарушен порядок или количество скобок.")


if __name__ == "__main__":
    main()