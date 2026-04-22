# Лабораторна робота №7
# Варіант 1
# Обробка винятку ділення на нуль

import logging

# Налаштування логування
logging.basicConfig(
    filename="errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    a = float(input("Введіть перше число: "))
    b = float(input("Введіть друге число: "))

    result = a / b
    print("Результат:", result)

except ZeroDivisionError:
    print("Помилка: ділення на нуль!")
    logging.error("Спроба ділення на нуль")

except ValueError:
    print("Помилка: введіть число!")
    logging.error("Некоректне введення даних")