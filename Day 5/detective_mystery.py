#DETECTIVE MYSTERY:

import time
import random

# ==========================================
#       DETECTIVE MYSTERY
#       THE MIDNIGHT CASE
# ==========================================

def line():
    print("\n" + "=" * 55)


def pause():
    time.sleep(0.7)


def intro():
    line()
    print("       🕵️ THE MIDNIGHT CASE")
    print("       A DETECTIVE MYSTERY GAME")
    line()

    name = input("\nEnter your detective name: ")

    print(f"\nWelcome, Detective {name}!")
    pause()

    print("\nCASE FILE #047")
    print("A priceless diamond disappeared from")
    print("Blackwood Mansion last night.")

    print("\nYou have been assigned to solve the case.")
    print("Find the clues. Question the suspects.")
    print("Identify the real culprit.")

    return name


# ==========================================
# GAME DATA
# ==========================================

suspects = {
    "1": {
        "name": "Alexander",
        "role": "The Butler",
        "statement": "I was arranging the dinner table.",
        "secret": "He noticed someone near the library.",
        "alibi": "Dinner preparation"
    },

    "2": {
        "name": "Victoria",
        "role": "The Owner's Daughter",
        "statement": "I was reading in my bedroom.",
        "secret": "She had argued about the diamond.",
        "alibi": "Reading"
    },

    "3": {
        "name": "Richard",
        "role": "The Business Partner",
        "statement": "I was making an important phone call.",
        "secret": "He had financial problems.",
        "alibi": "Phone call"
    },

    "4": {
        "name": "Daniel",
        "role": "The Gardener",
        "statement": "I was working outside.",
        "secret": "He saw a suspicious person.",
        "alibi": "Gardening"
    }
}


# ==========================================
# INVESTIGATION
# ==========================================

def investigate():
    score = 0
    clues_found = []

    print("\n\nYOUR INVESTIGATION BEGINS...")
    pause()

    while True:
        line()
        print("          INVESTIGATION MENU")
        line()

        print("1. Examine the Library")
        print("2. Examine the Garden")
        print("3. Examine the Study Room")
        print("4. Examine the Security Room")
        print("5. View collected clues")
        print("6. Return to main investigation")

        choice = input("\nChoose a location: ")

        if choice == "1":

            if "Broken Watch" not in clues_found:
                print("\nYou enter the library.")
                print("A broken watch is lying near the window.")
                print("Its time is stopped at 11:45 PM.")

                clues_found.append("Broken Watch")
                score += 20

                print("\nCLUE DISCOVERED! +20 points")

            else:
                print("\nYou have already examined the library.")

        elif choice == "2":

            if "Muddy Footprints" not in clues_found:
                print("\nYou inspect the garden.")
                print("You discover muddy footprints.")
                print("They appear to lead towards the study.")

                clues_found.append("Muddy Footprints")
                score += 20

                print("\nCLUE DISCOVERED! +20 points")

            else:
                print("\nYou have already examined the garden.")

        elif choice == "3":

            if "Secret Document" not in clues_found:
                print("\nYou search the study room.")
                print("Inside a drawer, you find a document.")
                print("It reveals that Richard had major debts.")

                clues_found.append("Secret Document")
                score += 20

                print("\nCLUE DISCOVERED! +20 points")

            else:
                print("\nYou have already searched this room.")

        elif choice == "4":

            if "Security Recording" not in clues_found:
                print("\nYou access the security room.")
                print("A recording shows someone entering")
                print("the library at approximately 11:45 PM.")

                clues_found.append("Security Recording")
                score += 20

                print("\nCLUE DISCOVERED! +20 points")

            else:
                print("\nYou already checked the recording.")

        elif choice == "5":

            print("\nYOUR COLLECTED CLUES:")

            if len(clues_found) == 0:
                print("No clues collected yet.")

            else:
                for clue in clues_found:
                    print("->", clue)

        elif choice == "6":
            break

        else:
            print("\nInvalid choice! Please try again.")

        pause()

    return clues_found, score


# ==========================================
# QUESTION THE SUSPECTS
# ==========================================

def question_suspects():

    score = 0
    questioned = []

    while True:

        line()
        print("          SUSPECT INTERROGATION")
        line()

        for key, person in suspects.items():
            print(key + ".", person["name"], "-", person["role"])

        print("5. Finish interrogation")

        choice = input("\nChoose a suspect: ")

        if choice in suspects:

            person = suspects[choice]

            if person["name"] not in questioned:

                print("\nInterviewing", person["name"])
                print("Statement:", person["statement"])

                pause()

                print("\n1. Ask about last night's activities")
                print("2. Ask about the missing diamond")
                print("3. Ask about suspicious activity")

                question = input("\nYour question: ")

                if question == "1":

                    print("\n", person["name"], "says:")
                    print(person["alibi"])

                    if choice == "4":
                        print("I was outside, but I heard")
                        print("someone moving near the library.")
                        score += 10

                    else:
                        print("I don't remember anything unusual.")

                elif question == "2":

                    if choice == "2":
                        print("\nVictoria becomes nervous.")
                        print("I only wanted to protect my family.")
                        score += 10

                    elif choice == "3":
                        print("\nRichard says:")
                        print("The diamond was valuable, of course.")

                    else:
                        print("\nI don't know anything about it.")

                elif question == "3":

                    if choice == "1":
                        print("\nAlexander says:")
                        print("I saw someone near the library.")
                        score += 10

                    else:
                        print("\nThe suspect avoids answering.")

                else:
                    print("\nInvalid question.")

                questioned.append(person["name"])

            else:
                print("\nYou have already questioned this suspect.")

        elif choice == "5":
            break

        else:
            print("\nInvalid suspect selection.")

        pause()

    return score


# ==========================================
# SOLVE THE FINAL MYSTERY
# ==========================================

def solve_case(clues, score):

    line()
    print("             FINAL INVESTIGATION")
    line()

    print("\nBefore making your accusation, review the evidence.")

    print("\nClues discovered:", len(clues))

    for clue in clues:
        print("->", clue)

    print("\nWho do you believe stole the diamond?")

    for key, person in suspects.items():
        print(key + ".", person["name"])

    accusation = input("\nEnter suspect number: ")

    # Final evidence checking
    if accusation == "3":

        if "Secret Document" in clues:

            print("\nYou present the financial evidence.")
            pause()

            if "Security Recording" in clues:

                print("\nThe security recording confirms")
                print("Richard's suspicious movements.")

                print("\nCASE SOLVED!")
                print("Richard was responsible for the theft.")
                score += 50

                return True, score

            else:
                print("\nYou have strong evidence,")
                print("but need the security recording.")

                print("The case remains inconclusive.")

                return False, score

        else:
            print("\nYou suspect Richard, but lack evidence.")
            print("You cannot prove your accusation.")

            return False, score

    elif accusation in suspects:

        print("\nYou accuse", suspects[accusation]["name"])

        if accusation == "1":
            print("Alexander looks surprised.")
            print("The evidence does not support your theory.")

        elif accusation == "2":
            print("Victoria denies the accusation.")
            print("Your investigation points elsewhere.")

        elif accusation == "4":
            print("Daniel denies everything.")
            print("You have accused the wrong person.")

        print("\nCASE NOT SOLVED.")
        return False, score

    else:
        print("\nInvalid accusation.")
        return False, score


# ==========================================
# MAIN GAME
# ==========================================

def main():

    while True:

        detective = intro()

        clues, investigation_score = investigate()

        interview_score = question_suspects()

        total_score = investigation_score + interview_score

        solved, final_score = solve_case(clues, total_score)

        line()
        print("             FINAL REPORT")
        line()

        print("Detective:", detective)
        print("Evidence collected:", len(clues))
        print("Final score:", final_score)

        if solved:

            if final_score >= 100:
                print("Rank: MASTER DETECTIVE")

            elif final_score >= 70:
                print("Rank: EXPERT DETECTIVE")

            else:
                print("Rank: JUNIOR DETECTIVE")

        else:
            print("Rank: CASE UNSOLVED")

        line()

        play_again = input(
            "\nWould you like to solve another case? (yes/no): "
        ).lower()

        if play_again != "yes":
            print("\nThank you for playing!")
            print("Detective signing off...")
            break


# Start the game
if __name__ == "__main__":
    main()


