from content import words, hints
from ui import states
import random, sys

i = random.randrange(len(words))
word, hint = words[i], hints[i]

attempts_allowed = 6
board = ['_' for _ in range(len(word))]
attempts = []

def print_hint():
    print("Hint: ", hint)

def print_hangman():
    state = 6 - attempts_allowed
    print(states[state])

def print_board():
    print("Your guess:  ", end="")
    for char in board:
        print(f"{char} ", end="") 
    print()

def print_attempts():
    attempts.sort()
    print("You have already tried: ", attempts)

def print_endgame(is_win):
    if is_win:
        print(f"Congratulations, the word is {word}! You've guessed correctly!")
    else:
        print(f"The word was {word}! Better luck next time!")

while attempts_allowed > 0 and "".join(board) != word:
    print_hint()
    print_board()
    print_hangman()
    print("Guesses left: ", attempts_allowed)
    if attempts:
        print_attempts()

    while True:
        guess = input("Enter your next guess: ") 
        if guess.upper() == word:
            print_endgame(is_win=True)
            sys.exit()

        if len(guess) == 1 and guess.isalpha():
            break
        else:
            print("Please only enter one alphabet. Try again.\n")
        
    if guess in attempts:
        print("You have already guessed this before! Try something else.\n")
        continue

    if guess not in attempts:
        attempts.append(guess)
    
    if guess.upper() not in word:
        attempts_allowed -= 1
        print("No characters matched!\n")
    else:
        count = 0
        for pos in range(len(word)):
            if guess.upper() == word[pos]:
                board[pos] = guess.upper()
                count += 1
        print(f"{count} characters matched!\n")
    
is_win = "".join(board) == word
print_endgame(is_win)
