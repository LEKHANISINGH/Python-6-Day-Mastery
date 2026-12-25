# Astrology project

from datetime import datetime

print("=" * 45)
print("        ✨ WELCOME TO ASTROVERSE ✨")
print("          Your Personal Zodiac Reader")
print("=" * 45)

# Zodiac information
zodiac_data = {
    "Aries": {
        "element": "Fire 🔥",
        "personality": "Confident, energetic, brave and adventurous.",
        "lucky_color": "Red",
        "lucky_number": 9
    },
    "Taurus": {
        "element": "Earth 🌱",
        "personality": "Reliable, patient, practical and determined.",
        "lucky_color": "Green",
        "lucky_number": 6
    },
    "Gemini": {
        "element": "Air 🌬️",
        "personality": "Curious, intelligent, social and expressive.",
        "lucky_color": "Yellow",
        "lucky_number": 5
    },
    "Cancer": {
        "element": "Water 🌊",
        "personality": "Caring, emotional, intuitive and loyal.",
        "lucky_color": "Silver",
        "lucky_number": 2
    },
    "Leo": {
        "element": "Fire 🔥",
        "personality": "Creative, confident, passionate and generous.",
        "lucky_color": "Gold",
        "lucky_number": 1
    },
    "Virgo": {
        "element": "Earth 🌱",
        "personality": "Analytical, thoughtful, organized and hardworking.",
        "lucky_color": "Navy Blue",
        "lucky_number": 5
    },
    "Libra": {
        "element": "Air 🌬️",
        "personality": "Balanced, charming, diplomatic and artistic.",
        "lucky_color": "Pink",
        "lucky_number": 6
    },
    "Scorpio": {
        "element": "Water 🌊",
        "personality": "Passionate, mysterious, focused and determined.",
        "lucky_color": "Maroon",
        "lucky_number": 8
    },
    "Sagittarius": {
        "element": "Fire 🔥",
        "personality": "Optimistic, adventurous, honest and independent.",
        "lucky_color": "Purple",
        "lucky_number": 3
    },
    "Capricorn": {
        "element": "Earth 🌱",
        "personality": "Disciplined, ambitious, responsible and practical.",
        "lucky_color": "Brown",
        "lucky_number": 8
    },
    "Aquarius": {
        "element": "Air 🌬️",
        "personality": "Original, independent, creative and imaginative.",
        "lucky_color": "Blue",
        "lucky_number": 4
    },
    "Pisces": {
        "element": "Water 🌊",
        "personality": "Kind, imaginative, compassionate and intuitive.",
        "lucky_color": "Sea Green",
        "lucky_number": 7
    }
}


# Function to find zodiac sign
def get_zodiac(day, month):

    if (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "Aries"

    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "Taurus"

    elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
        return "Gemini"

    elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
        return "Cancer"

    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "Leo"

    elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
        return "Virgo"

    elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
        return "Libra"

    elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
        return "Scorpio"

    elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
        return "Sagittarius"

    elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "Capricorn"

    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "Aquarius"

    else:
        return "Pisces"


# Taking user details
name = input("\nEnter your name: ").strip()

dob = input("Enter your date of birth (DD-MM-YYYY): ")

try:
    birth_date = datetime.strptime(dob, "%d-%m-%Y")

    if birth_date.date() > datetime.today().date():
        print("\nYour date of birth cannot be in the future.")

    elif not name:
        print("\nPlease enter a valid name.")

    else:
        day = birth_date.day
        month = birth_date.month

        zodiac = get_zodiac(day, month)
        details = zodiac_data[zodiac]

        print("\n" + "=" * 45)
        print(f"       ✨ ASTROLOGY REPORT FOR {name.upper()} ✨")
        print("=" * 45)

        print(f"\n🌟 Zodiac Sign  : {zodiac}")
        print(f"🌍 Element      : {details['element']}")
        print(f"💫 Personality  : {details['personality']}")
        print(f"🎨 Lucky Color  : {details['lucky_color']}")
        print(f"🔢 Lucky Number : {details['lucky_number']}")

        print("\n✨ Your Astro Message:")
        print("Believe in yourself, keep learning and")
        print("make your own opportunities!")

        print("\n" + "=" * 45)
        print("   Thank you for exploring AstroVerse!")
        print("=" * 45)

except ValueError:
    print("\nInvalid date format!")
    print("Please enter your DOB in DD-MM-YYYY format.")

print("\nNote: Astrology is for entertainment purposes only.")
