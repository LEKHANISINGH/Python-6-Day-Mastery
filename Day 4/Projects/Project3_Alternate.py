# Birthday Email Automation System 🎂

import smtplib

# Take input from user
name = input("Enter birthday person's name: ")
email = input("Enter their email address: ")

# Gmail sender details
my_email = input("Enter your Gmail address: ")
password = input("Enter your Gmail App Password: ")

# Create birthday message
subject = "Happy Birthday!"

message = f"""
Hello {name},

Wishing you a very Happy Birthday!

May your life be filled with happiness,
success and lots of beautiful memories.

Have a wonderful day!

Best Wishes,
{my_email}
"""

# Connect to Gmail server
try:
    server = smtplib.SMTP("smtp.gmail.com", 587)

    # Start secure connection
    server.starttls()

    # Login to Gmail
    server.login(my_email, password)

    # Send email
    server.sendmail(
        my_email,
        email,
        f"Subject: {subject}\n\n{message}"
    )

    print("Birthday email sent successfully!")

    # Close connection
    server.quit()

except Exception as e:
    print("Something went wrong:", e)
