class Calculator:
    """Класс с базовой бизнес-логикой для демонстрации unit-тестов."""

    def add(self, a, b):
        """Сложение двух чисел."""
        return a + b

    def subtract(self, a, b):
        """Вычитание."""
        return a - b

    def multiply(self, a, b):
        """Умножение."""
        return a * b

    def divide(self, a, b):
        """
        Деление a на b.
        Возбуждает ValueError при делении на ноль.
        """
        if b == 0:
            raise ValueError("Деление на ноль недопустимо")
        return a / b

    def is_prime_number(self, n):
        """
        Проверяет, является ли n простым числом.
        Простое число — натуральное > 1, делящееся только на 1 и на себя.
        """
        if not isinstance(n, int):
            raise TypeError("Аргумент должен быть целым числом")
        if n < 2:
            return False
        # Проверяем делители до sqrt(n) включительно
        i = 2
        while i * i <= n:
            if n % i == 0:
                return False
            i += 1
        return True
