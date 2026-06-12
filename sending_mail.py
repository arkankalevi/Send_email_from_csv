import csv
from email.message import EmailMessage
import smtplib


def get_credentials(filepath):
    with open(filepath, "r") as f:
        email_address = f.readline().strip()
        email_pass = f.readline().strip()

    return email_address, email_pass


def login(email_address, email_pass, s):
    s.ehlo()
    s.starttls()
    s.ehlo()
    s.login(email_address, email_pass)
    print("login")


def send_email():
    s = smtplib.SMTP("smtp.gmail.com", 587)

    email_address, email_pass = get_credentials("./credentials.txt")

    login(email_address, email_pass, s)

    subject = "Welcome to Python"

    body = """
Python is an interpreted, high-level,
general-purpose programming language.

Created by Guido van Rossum and first released in 1991,
Python's design philosophy emphasizes code readability
with its notable use of significant whitespace.
"""

    with open("email.csv", newline="") as csvfile:
        spamreader = csv.reader(csvfile)

        for row in spamreader:
            recipient = row[0].strip()

            message = EmailMessage()
            message["From"] = email_address
            message["To"] = recipient
            message["Subject"] = subject
            message.set_content(body)

            s.send_message(message)

            print(f"Send To {recipient}")

    s.quit()
    print("sent")


if __name__ == "__main__":
    send_email()