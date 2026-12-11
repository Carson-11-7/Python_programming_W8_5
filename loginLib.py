import hashlib

CREDENTIALS_FILE = "credentials.txt"
DELIMITER = ";"


def hash_password(password: str) -> str:
    return hashlib.md5(password.encode("UTF-8")).hexdigest()


def read_credentials() -> list[list[str]]:
    credentials: list[list[str]] = []
    try:
        with open(CREDENTIALS_FILE, "r", encoding="UTF-8") as source:
            for row in source:
                row = row.strip()
                if row:
                    credentials.append(row.split(DELIMITER))
    except FileNotFoundError:
        pass
    return credentials


def register(username: str, password: str) -> None:
    user_id = len(read_credentials())
    row = DELIMITER.join([str(user_id), username, hash_password(password)])
    with open(CREDENTIALS_FILE, "a", encoding="UTF-8") as filehandle:
        filehandle.write(row + "\n")
    return None


def viewProfile(username: str) -> list[str]:
    for user in read_credentials():
        if user[1] == username:
            return user
    return []


def login(username: str, password: str) -> list[str]:
    user = viewProfile(username)
    if user and user[2] == hash_password(password):
        return user
    return []


def change_password(username: str, new_password: str) -> None:
    credentials = read_credentials()
    for user in credentials:
        if user[1] == username:
            user[2] = hash_password(new_password)
    with open(CREDENTIALS_FILE, "w", encoding="UTF-8") as filehandle:
        for user in credentials:
            filehandle.write(DELIMITER.join(user) + "\n")
    return None
