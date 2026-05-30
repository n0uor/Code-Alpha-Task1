import random

def play_hangman():
    word_list = ["python", "hangman", "coding", "developer", "internship"]
    chosen_word = random.choice(word_list)
    
    guessed_letters = []
    display_word = ["_"] * len(chosen_word)
    attempts_left = 6
    game_over = False
    
    print("\n=== Hangman Game ===")
    
    while not game_over:
        print("\nWord: " + " ".join(display_word))
        print(f"Attempts left: {attempts_left}")
        if guessed_letters:
            print(f"Guessed letters: {', '.join(guessed_letters)}")
        
        guess = input("Guess a letter: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        
        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue
        
        guessed_letters.append(guess)
        
        if guess in chosen_word:
            print("Good guess!")
            for i, letter in enumerate(chosen_word):
                if letter == guess:
                    display_word[i] = guess
        else:
            print("Wrong guess!")
            attempts_left -= 1
        
        if "_" not in display_word:
            print(f"\n Congratulations! You guessed the word: {chosen_word}")
            game_over = True
        elif attempts_left == 0:
            print(f"\n💀 Game over! The word was: {chosen_word}")
            game_over = True

# Main program
while True:
    play_hangman()
    again = input("\nPlay again? (y/n): ").lower()
    if again != 'y':
        print("Goodbye!")
        break