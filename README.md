# Python Practice

Beginner Python projects I built while learning the language by following a YouTube tutorial series. Each script is a small, self-contained program that practices core Python concepts.

## Projects

| File | What it does | Concepts practiced |
|---|---|---|
| `Choose_Your_Own_Adventure.py` | Text adventure where your choices lead to different endings | Conditionals, user input |
| `Numberguesser.py` | Guess a randomly generated number | Loops, `random`, input validation |
| `Password_manager.py` | Stores and encrypts passwords locally | File I/O, encryption with `cryptography` (Fernet) |
| `Pig_Project.py` | Multiplayer dice game: roll to reach a target score | Loops, functions, game state |
| `QuizGame.py` | Asks questions and keeps score | Conditionals, string handling |
| `Rock_Paper_Scissors.py` | Play rock, paper, scissors against the computer | Loops, `random`, conditionals |

## How to run

Requires Python 3.

    python3 Numberguesser.py

The password manager also needs the `cryptography` package:

    pip install cryptography

## Note on the password manager

On first run, `Password_manager.py` creates a local `key.key` (encryption key) and `password.txt` (stored passwords). Both are excluded from this repository with `.gitignore` for security.

## What's next

I'm building on these fundamentals with original projects in economic data analysis and finance. See my other repositories.