import loginLib as lib


def ask_choice() -> int:
    try:
        return int(input("Your choice: "))
    except ValueError:
        return -1


def show_main_options() -> None:
    print("Options:\n1 - Login\n2 - Register\n0 - Exit")
    return None


def show_user_options() -> None:
    print("User menu:\n1 - View profile\n2 - Change password\n0 - Log out")
    return None


def user_menu(user: list[str]) -> None:
    while True:
        show_user_options()
        choice = ask_choice()
        if choice == 1:
            print("Profile ID {} - {}".format(user[0], user[1]))
        elif choice == 2:
            print("Feature not implemented.")
        elif choice == 0:
            print("Logging out...")
            print()
            break
        else:
            print("Unknown option!")
        print()
    return None


def main() -> None:
    print("Program starting.")
    while True:
        show_main_options()
        choice = ask_choice()
        if choice == 1:
            username = input("Insert username: ")
            password = input("Insert password: ")
            user = lib.login(username, password)
            if user:
                print("Authentication successful!")
                print()
                user_menu(user)
                continue
            print("Authentication failed!")
        elif choice == 2:
            username = input("Insert username: ")
            password = input("Insert password: ")
            lib.register(username, password)
            print("User registration completed!")
        elif choice == 0:
            print("Exiting program.")
            print()
            break
        else:
            print("Unknown option!")
        print()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
