# Псевдокод:
# Створити декоратор input_error для обробки помилок введення.
# Розділити введення користувача на команду та аргументи.
# Додаємо функції для команд: add, change, phone, all.
# Запустити цикл роботи бота.
# Обробляємо команди користувача.
# Якщо команда невідома — виводимо повідомлення про помилку.


def input_error(func):
    # Декоратор для обробки помилок у функціях-командах
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except KeyError:
            return "Enter user name."
        except IndexError:
            return "Enter the argument for the command"

    return inner


def parse_input(user_input):
    # Розділяємо введений текст на окремі частини
    parts = user_input.split()

    # Якщо користувач нічого не ввів
    if not parts:
        return "", []

    # Перша частина — команда, решта — аргументи
    command = parts[0].lower()
    args = parts[1:]
    return command, args


@input_error
def add_contact(args, contacts):
    # Додаємо новий контакт

    # Якщо не вистачає імені або телефону
    if len(args) < 2:
        raise IndexError

    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts):
    # Змінюємо номер телефону існуючого контакту

    # Якщо не вистачає імені або телефону
    if len(args) < 2:
        raise IndexError

    name, phone = args

    # Якщо контакту немає, викликаємо помилку KeyError
    if name not in contacts:
        raise KeyError

    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(args, contacts):
    # Показуємо номер телефону за іменем

    # Якщо користувач не ввів ім'я
    if len(args) < 1:
        raise IndexError

    name = args[0]
    return contacts[name]


@input_error
def show_all(contacts):
    # Показуємо всі контакти
    if not contacts:
        return "No contacts."

    result = ""

    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"

    return result.strip()


def main():
    # Створюємо порожній словник для контактів
    contacts = {}

    print("Welcome to the Jarvis assistant!")

    while True:
        # Отримуємо команду від користувача
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        # Привітання
        if command == "hello":
            print("How can I help you?")

        # Додати контакт
        elif command == "add":
            print(add_contact(args, contacts))

        # Зміна контакту
        elif command == "change":
            print(change_contact(args, contacts))

        # Показати телефон контакту
        elif command == "phone":
            print(show_phone(args, contacts))

        # Показати всі контакти
        elif command == "all":
            print(show_all(contacts))

        # Завершення роботи бота
        elif command in ["close", "exit"]:
            print("Good bye sir!")
            break

        # Якщо команда невідома
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()