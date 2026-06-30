import random

def play_hangman():
    # 1. Small list of 5 predefined words
    words_pool = ["python", "coding", "script", "github", "solver"]
    secret_word = random.choice(words_pool)
    
    guessed_letters = set()
    incorrect_guesses = 0
    max_lives = 6 # Limit incorrect guesses to 6
    
    print("--- Welcome to CodeAlpha Hangman Game! ---")
    
    while incorrect_guesses < max_lives:
        # Display current word progress[cite: 2]
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print("\nWord to guess: ", display_word.strip())
        print(f"Remaining lives: {max_lives - incorrect_guesses}")
        
        # Check if player won
        if "_" not in display_word:
            print(f"\n🎉 Congratulations! You guessed the word: '{secret_word}' correctly!")
            return
            
        # Get user input[cite: 2]
        guess = input("Guess a letter: ").lower().strip()
        
        # Input validation[cite: 2]
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Please enter a single, valid alphabetical letter.")
            continue
            
        if guess in guessed_letters:
            print(f"⚠️ You already guessed '{guess}'. Try a different letter.")
            continue
            
        guessed_letters.add(guess)
        
        # Process the guess[cite: 2]
        if guess in secret_word:
            print(f"✅ Good job! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"❌ Wrong guess! '{guess}' is not in the word.")
            
    print(f"\n💀 Game Over! You ran out of lives. The word was: '{secret_word}'")

if __name__ == "__main__":
    play_hangman()
