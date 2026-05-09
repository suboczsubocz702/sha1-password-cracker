import hashlib

def crack_sha1_hash(hash, use_salts=False):
    with open("top-10000-passwords.txt", "r") as file:
        passwords = file.read().splitlines()

    salts = []

    if use_salts:
        with open("known-salts.txt", "r") as file:
            salts = file.read().split()

    for password in passwords:

        if not use_salts:
            hashed = hashlib.sha1(password.encode("utf-8")).hexdigest()

            if hashed == hash:
                return password

        else:
            for salt in salts:

                hashed = hashlib.sha1(
                        (salt + password).encode("utf-8")
                        ).hexdigest()

                if hashed == hash:
                    return password

                hashed = hashlib.sha1(
                        (password + salt).encode("utf-8")
                        ).hexdigest()

                if hashed == hash:
                    return password

    return "PASSWORD NOT IN DATABASE"
