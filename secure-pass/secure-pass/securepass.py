"""SecurePass: generate strong passwords and check existing ones, fully offline."""
import argparse
import getpass
import math
import secrets
import string

SYMBOLS = "!@#$%^&*()-_=+[]{}?"
GROUPS = (string.ascii_lowercase, string.ascii_uppercase, string.digits, SYMBOLS)
COMMON = {"password", "password123", "123456", "123456789", "12345678",
          "qwerty", "qwerty123", "admin", "admin123", "welcome", "iloveyou"}


def generate(length=16):
    """Return a random password with at least one character from each group."""
    if not 12 <= length <= 128:
        raise ValueError("length must be between 12 and 128")
    alphabet = "".join(GROUPS)
    while True:
        password = "".join(secrets.choice(alphabet) for _ in range(length))
        if all(any(c in group for c in password) for group in GROUPS):
            return password


def check(password):
    """Return a rough rating: weak, medium or strong."""
    if password.lower() in COMMON or len(set(password)) < 5:
        return "weak"
    pool = sum(len(g) for g in GROUPS if any(c in g for c in password))
    bits = len(password) * math.log2(pool or 1)
    if len(password) < 8 or bits < 50:
        return "weak"
    if len(password) < 12 or bits < 70:
        return "medium"
    return "strong"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    gen = sub.add_parser("generate", help="create a new password")
    gen.add_argument("-l", "--length", type=int, default=16)
    sub.add_parser("check", help="rate a password (typing stays hidden)")
    args = parser.parse_args()

    if args.command == "generate":
        try:
            print(generate(args.length))
        except ValueError as error:
            parser.error(str(error))
    else:
        print("Strength:", check(getpass.getpass("Password: ")))


if __name__ == "__main__":
    main()
