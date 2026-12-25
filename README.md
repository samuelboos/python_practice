# Python Practice

Beginner Python projects I built while learning the language by following a YouTube tutorial series. Each script is a small, self-contained program that practices core Python concepts.

## Projects

| File | What it does | Concepts practiced |
|---|---|---|
| `Choose_Your_Own_Adventure.py` | Text adventure where your choices at a river and a bridge lead to different endings | Nested conditionals, user input |
| `Madlibs_Generator.py` | Reads a story template from `story.txt`, asks for a word for each `<placeholder>`, and prints the finished story | File reading, string parsing, sets, dictionaries |
| `Numberguesser.py` | Guess a random number within a range you choose; tells you if you're too high or too low and counts your guesses | `while` loops, `random`, input validation |
| `Password_manager.py` | Saves account passwords encrypted and decrypts them to view | File I/O, functions, encryption with `cryptography` (Fernet) |
| `Pig_Project.py` | Pig dice game for 2–4 players: roll to build points, but rolling a 1 ends your turn; first to 50 wins | Functions, nested loops, lists, game state |
| `QuizGame.py` | Four-question boating quiz that scores you as a percentage | Conditionals, string handling |
| `Rock_Paper_Scissors.py` | Play rock, paper, scissors against the computer and track wins | Loops, `random`, conditionals |
| `Timed_Math_Questions.py` | Ten random arithmetic problems; times how long you take to answer them all | `random`, `time`, functions, loops |

## How to run

Requires Python 3.

    python3 Numberguesser.py

The password manager also needs the `cryptography` package:

    pip install cryptography

## Note on the password manager

The password manager reads an encryption key from `key.key` and stores passwords in `password.txt`. To generate a key, uncomment the `write_key()` function and run it once. Both files are excluded from this repository with `.gitignore` for security.

## What's next

I'm building on these fundamentals with original projects in economic data analysis and finance. See my other repositories.
