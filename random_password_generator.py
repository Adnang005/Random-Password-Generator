import secrets
import string
import re


class PasswordGenerator:

    def __init__(self):
        self.min_length = 8
        self.max_length = 64

        self.characters = (
            string.ascii_letters
            + string.digits
            + "!@#$%^&*()_+-=[]{}|;:,.<>?"
        )

    def get_length(self):
        while True:
            try:
                length = int(
                    input(
                        f"Enter password length "
                        f"({self.min_length}-{self.max_length}): "
                    )
                )

                if self.min_length <= length <= self.max_length:
                    return length

                print("Please enter a length between 8 and 64.")

            except ValueError:
                print("Please enter a valid number.")

    def generate_password(self, length):
        password = "".join(
            secrets.choice(self.characters)
            for _ in range(length)
        )

        return password

    def check_strength(self, password):
        length = len(password)

        has_lower = bool(re.search(r"[a-z]", password))
        has_upper = bool(re.search(r"[A-Z]", password))
        has_digit = bool(re.search(r"\d", password))
        has_symbol = bool(re.search(r"[^a-zA-Z0-9]", password))

        score = 0

        if length >= 8:
            score += 1

        if length >= 12:
            score += 1

        if has_lower:
            score += 1

        if has_upper:
            score += 1

        if has_digit:
            score += 1

        if has_symbol:
            score += 1

        if score <= 2:
            return "Weak Password"

        elif score <= 4:
            return "Moderate Password"

        else:
            return "Strong Password"


def main():

    generator = PasswordGenerator()

    print("=" * 40)
    print("     RANDOM PASSWORD GENERATOR")
    print("=" * 40)

    length = generator.get_length()

    password = generator.generate_password(length)

    strength = generator.check_strength(password)

    print("\nGenerated Password:")
    print(password)

    print("\nPassword Strength:")
    print(strength)


if __name__ == "__main__":
    main()