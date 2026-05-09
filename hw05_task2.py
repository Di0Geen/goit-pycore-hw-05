# Псевдокод:
# Імпортувати модуль re
# Імпортувати Callable та Generator
#
# Функція generator_numbers(text)
# Знайти всі числа у тексті за допомогою регулярного виразу
# Перебрати всі знайдені числа
# Перетворити кожне число у float
# Повернути число через yield
#
# Функція sum_profit(text, func)
# Викликати функцію-генератор func(text)
# Порахувати суму всіх чисел
# Повернути загальну суму
#
# Створити текст із доходами
# Викликати sum_profit
# Вивести результат


import re  # Імпортуємо модуль re для роботи з регулярними виразами
from typing import Callable, Generator  # Імпортуємо типи для опису функцій


def generator_numbers(text: str) -> Generator[float, None, None]:
    # Знаходимо всі цілі та дробові числа в тексті.
    numbers = re.findall(r"\d+\.\d+|\d+", text)

    # Перебираємо знайдені числа по одному.
    for number in numbers:
        # Перетворюємо рядок у число float та повертаємо його через yield.
        yield float(number)


def sum_profit(
    text: str,
    func: Callable[[str], Generator[float, None, None]]
) -> float:
    # Повертаємо суму всіх чисел, які знайде генератор.
    return sum(func(text))


text = (
    "Загальний дохід працівника складається з декількох частин: "
    "2000 доларів основний дохід, та додатковим доходом 250.50 і 400.99 доларів. "
)

# Викликаємо функцію sum_profit і передаємо їй текст та генератор.
total_income = sum_profit(text, generator_numbers)

# Виводимо результат.
print(f"Загальний дохід працівника: {total_income} $")