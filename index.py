import csv
import smtplib

def automatic_email():

    # Sender email credentials
    sender_email = "your mail"
    app_password = "your google app password"

    # Read email content from file
    with open("content.txt", "r") as file:
        content = file.read()

    # Connect to Gmail SMTP server
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(sender_email, app_password)

    # Read CSV file
    with open("maillist.csv", "r") as csv_file:
        reader = csv.DictReader(csv_file)

        for row in reader:
            name = row["name"]
            email = row["email"]

            # Personalize message
            message = content.format(name=name)

            # Email format
            full_message = f"Subject: Test Mail\n\n{message}"

            # Send mail
            server.sendmail(sender_email, email, full_message)
            print(f"Mail sent to {name} ({email})")

    server.quit()
    print("All mails sent successfully!")

automatic_email()
