

def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except IndexError:
            return "Enter user name."
        except KeyError:
            return "Contact not found."
    return inner


def parse_input(user_input):
    parts = user_input.split()
    if not parts:
        return "", []
    cmd, *args = parts
    cmd = cmd.lower()
    return cmd, args


@input_error
def add_contact(args, contacts):
    name, phone = args  # ValueError якщо не 2 значення
    contacts[name] = phone
    return "Contact added."


@input_error
def show_phone(args, contacts):
    name = args[0]  # IndexError якщо ім'я не ввели
    return contacts[name]  # KeyError якщо контакту нема


@input_error
def change_contact(args, contacts):
    name, phone = args  # ValueError якщо не 2 значення
    contacts[name]  # KeyError якщо контакту нема
    contacts[name] = phone
    return "Contact updated."


@input_error
def show_all(contacts):
    if not contacts:
        return "No contacts saved."

    result = ""
    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"

    return result.strip()


def main():
    print("Welcome to the assistant bot!")
    contacts = {}

    while True:
        user_input = input("Enter a command: ")
        command, args = parse_input(user_input)

        if command in ["exit", "close"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()