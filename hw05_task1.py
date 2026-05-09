# Псевдокод:
# Функція caching_fibonacci
# Створити порожній словник cache
#
# Функція fibonacci(n)
# Якщо n <= 0, повернути 0
# Якщо n == 1, повернути 1
# Якщо n є в cache, повернути cache[n]
#
# cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
# Повернути cache[n]
#
# Повернути функцію fibonacci


def caching_fibonacci():
    # Створюємо словник для збереження вже обчислених чисел Фібоначчі
    cache = {}

    # Функція для обчислення числа Фібоначчі
    def fibonacci(n):
        # Базові випадки
        if n <= 0:
            return 0

        if n == 1:
            return 1

        # Якщо значення вже є в кеші, повертаємо його без повторного обчислення
        if n in cache:
            return cache[n]

        # Якщо значення ще немає в кеші, обчислюємо його рекурсивно
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)

        # Повертаємо обчислене значення
        return cache[n]

    # Повертаємо внутрішню функцію fibonacci
    return fibonacci


# Отримуємо функцію fibonacci
fib = caching_fibonacci()

# Використовуємо функцію fibonacci для обчислення чисел Фібоначчі
print(fib(10))  # Виведе 55
print(fib(15))  # Виведе 610
print(fib(20))  # Виведе 6765
print(fib(30))  # Виведе 832040