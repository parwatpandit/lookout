from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()


def hash_password(password):
    return password_hash.hash(password)


def check_password(password, hashed):
    return password_hash.verify(password, hashed)


if __name__ == "__main__":
    first = hash_password("spiderman")
    second = hash_password("spiderman")

    print(first)
    print(second)
    print(check_password("spiderman", first))
    print(check_password("batman", first))