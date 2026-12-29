# TYPEMASTER🤣 PROJECT:

import time
import random

print("=" * 40)
print("       TYPEMASTER")
print("     TYPING SPEED TEST")
print("=" * 40)

name = input("\nEnter your name: ")

sentences = [
    "Python is easy to learn",
    "Practice makes you better",
    "I love programming",
    "Learning is a daily process",
    "Coding is fun and creative"
]

while True:

    print("\n========== MAIN MENU ==========")
    print("1. Start Typing Test")
    print("2. View Instructions")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        sentence = random.choice(sentences)

        print("\nType the following sentence:")
        print("\n", sentence)

        input("\nPress Enter to start...")

        start = time.time()

        typed = input("\nStart typing: ")

        end = time.time()

        # Calculate time
        total_time = end - start

        # Count characters
        original_length = len(sentence)
        typed_length = len(typed)

        # Count correct characters
        correct = 0

        for i in range(min(original_length, typed_length)):

            if sentence[i] == typed[i]:
                correct += 1

        # Calculate accuracy
        if original_length > 0:
            accuracy = (correct / original_length) * 100
        else:
            accuracy = 0

        # Calculate typing speed
        minutes = total_time / 60

        if minutes > 0:
            wpm = (typed_length / 5) / minutes
        else:
            wpm = 0

        print("\n========== RESULTS ==========")

        print("Player:", name)
        print("Time Taken:", round(total_time, 2), "seconds")
        print("Total Characters:", original_length)
        print("Correct Characters:", correct)
        print("Accuracy:", round(accuracy, 2), "%")
        print("Typing Speed:", round(wpm, 2), "WPM")

        if accuracy >= 90:
            print("\nExcellent Typing!")

        elif accuracy >= 70:
            print("\nGood Job! Keep Practising.")

        else:
            print("\nYou need more practice.")

        print("=============================")

    elif choice == "2":

        print("\n========== INSTRUCTIONS ==========")
        print("1. Select Start Typing Test.")
        print("2. Read the displayed sentence.")
        print("3. Type the sentence correctly.")
        print("4. Press Enter to submit.")
        print("5. Your speed and accuracy will appear.")
        print("==================================")

    elif choice == "3":

        print("\nThank you for playing TYPEMASTER!")
        print("Goodbye", name, "!")
        break

    else:

        print("\nInvalid choice! Please enter 1, 2 or 3.")

    input("\nPress Enter to continue...")
