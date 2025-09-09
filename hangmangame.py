import random

# Word list for kids
words = [
    "apple", "banana", "grape", "orange", "mango",
    "dog", "cat", "lion", "tiger", "zebra",
    "car", "bus", "train", "plane", "boat",
    "red", "blue", "green", "yellow", "pink",
    "book", "chair", "table", "ball", "doll",
    "fish", "bird", "duck", "frog", "goat",
    "milk", "egg", "cake", "bread", "rice"
]

def hangman():
    word = random.choice(words)  # Random word
    guessed_letters = []         # Letters guessed by user
    attempts = 6                 # Number of chances
    
    print("🎮 Welcome to Hangman!")
    print("_ " * len(word))  # Hide the word with underscores
    
    while attempts > 0:
        guess = input("Guess a letter: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("⚠️ Please enter a single letter!")
            continue
        
        if guess in guessed_letters:
            print("❌ You already guessed that letter!")
            continue
        
        guessed_letters.append(guess)
        
        if guess in word:
            print("✅ Good guess!")
        else:
            attempts -= 1
            print(f"❌ Wrong! {attempts} attempts left.")
        
        # Show current progress
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        print(display_word)
        
        # Check win
        if "_" not in display_word:
            print("🎉 Congratulations! You guessed the word:", word)
            break
    else:
        print("💀 Game Over! The word was:", word)

# Run the game
hangman()
