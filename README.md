# Random-Password-Generator

A simple command-line tool written in Python that generates a random password of a length you choose and then rates its strength as **Weak**, **Moderate** or **Strong**.

Passwords are created with Python's `secrets` module, which is designed for security-sensitive randomness. This makes it a better choice than the `random` module, which is not suitable for passwords.

## Features

- Password length from **8 to 64** characters
- Uses the cryptographically secure `secrets` module
- Character pool of **88 characters**: lowercase, uppercase, digits and symbols
- Input validation: non-numeric and out-of-range lengths are rejected and the user is asked again
- Automatic strength rating of the generated password
- Object-oriented design with a single `PasswordGenerator` class
- No external libraries needed

## Character set

| Type | Characters | Count |
|---|---|---|
| Lowercase letters | `a–z` | 26 |
| Uppercase letters | `A–Z` | 26 |
| Digits | `0–9` | 10 |
| Symbols | `! @ # $ % ^ & * ( ) _ + - = [ ] { } \| ; : , . < > ?` | 26 |
| **Total** | | **88** |

## Requirements

- Python 3.6 or higher (the `secrets` module was added in 3.6)
- Standard library only (`secrets`, `string`, `re`). No installation needed.

## How to run

```bash
git clone https://github.com/<your-username>/random-password-generator.git
cd random-password-generator
python random_password_generator.py
```

## Example

The password below is only an example. Every run produces a different one.

```
========================================
     RANDOM PASSWORD GENERATOR
========================================
Enter password length (8-64): 16

Generated Password:
k#7Tq!mZ9e,Rw2^L

Password Strength:
Strong Password
```

Invalid input is handled without crashing:

```
Enter password length (8-64): abc
Please enter a valid number.
Enter password length (8-64): 3
Please enter a length between 8 and 64.
Enter password length (8-64): 12
```

## How it works

| Method | What it does |
|---|---|
| `get_length()` | Asks for the length in a loop until the user enters a whole number between 8 and 64 |
| `generate_password(length)` | Picks `length` characters from the pool, each one chosen independently with `secrets.choice()` |
| `check_strength(password)` | Scores the password and returns its rating |
| `main()` | Runs the program: get length, generate, rate, print |

### Strength scoring

The checker awards **one point** for each of the following (maximum 6):

| Check | Point |
|---|---|
| Length is at least 8 | +1 |
| Length is at least 12 | +1 |
| Contains a lowercase letter | +1 |
| Contains an uppercase letter | +1 |
| Contains a digit | +1 |
| Contains a symbol | +1 |

| Score | Rating |
|---|---|
| 0–2 | Weak Password |
| 3–4 | Moderate Password |
| 5–6 | Strong Password |

Because the minimum length is 8, every generated password already scores 1 point for length.

### How long should a password be?

Each character is picked at random from 88 possibilities, so every extra character makes the password much harder to guess. These are approximate figures:

| Length | Approximate strength |
|---|---|
| 8 | about 52 bits |
| 12 | about 77 bits |
| 16 | about 103 bits |
| 20 | about 129 bits |

For important accounts, **16 characters or more** is a good choice, and a password manager makes long passwords easy to use.

## Project structure

```
random-password-generator/
├── random_password_generator.py
├── README.md
├── .gitignore
└── LICENSE
```

## Known limitations

- Passwords are fully random, so a short password may happen to miss a character type (for example, no symbol). It can then be rated *Moderate* even though it was randomly generated.
- The rating only checks length and which character types are present. It does not measure true randomness or check against common-password lists.
- It generates one password per run, and there is no option to choose which character types to include.
- Similar-looking characters (`O`/`0`, `l`/`1`/`I`) are not excluded.
- The password is printed to the screen and is not copied to the clipboard or saved anywhere.
- The error message text "between 8 and 64" is typed directly in the code instead of using `min_length` and `max_length`.

## Possible improvements

- [ ] Guarantee at least one character from each selected type
- [ ] Let the user turn character types on or off
- [ ] Option to exclude look-alike characters
- [ ] Generate several passwords at once
- [ ] Copy to clipboard
- [ ] Add a passphrase mode (random words)
- [ ] Unit tests with `pytest`
- [ ] A simple GUI version with Tkinter

## Security notes

- Passwords are generated and shown locally and are never stored or sent anywhere.
- Do not share generated passwords in screenshots, chats or commits.
- Use a different password for every account.

## Author

Your Name: https://github.com/Adnang005
