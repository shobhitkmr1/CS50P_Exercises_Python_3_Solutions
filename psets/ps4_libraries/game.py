import random


def evaluate_guess(secret, guess):
    if guess < secret:
        return "Too small!"
    if guess > secret:
        return "Too large!"
    return "Just right!"


def get_positive_int(prompt):
    while True:
        try:
            n = int(input(prompt))
            if n > 0:
                return n
        except ValueError:
            pass


def main():
    level = get_positive_int("Level: ")
    secret = random.randint(1, level)
    while True:
        guess = get_positive_int("Guess: ")
        result = evaluate_guess(secret, guess)
        print(result)
        if result == "Just right!":
            break


if __name__ == "__main__":
    main()
