# ---------------------------------------------------------------------------
# Commented by Antigravity
# ---------------------------------------------------------------------------

import datetime

# ---------------------------------------------------------------------------
# Email class: represents a single email message with metadata and read state
# ---------------------------------------------------------------------------
class Email:
    # Initialize the email with sender, receiver, subject, body, and timestamp
    def __init__(self, sender, receiver, subject, body):
        self.sender = sender
        self.receiver = receiver
        self.subject = subject
        self.body = body
        self.timestamp = datetime.datetime.now()
        self.read = False

    # -----------------------------------------------------------------------
    # Mark this email as read
    # -----------------------------------------------------------------------
    def mark_as_read(self):
        self.read = True

    # -----------------------------------------------------------------------
    # Display the complete email details and mark it as read
    # -----------------------------------------------------------------------
    def display_full_email(self):
        self.mark_as_read()
        print(f"\n{' Email ':-^29}")
        print(f"{'From:':<10}{self.sender.name}")
        print(f"{'To:':<10}{self.receiver.name}")
        print(f"{'Subject:':<10}{self.subject}")
        print(f"{'Received:':<10}{self.timestamp.strftime('%Y-%m-%d %H:%M')}")
        print(f"{'Body:':<10}{self.body}")
        print(f"{'':-^29}\n")

    # -----------------------------------------------------------------------
    # Return a compact one-line summary of the email for inbox listings
    # -----------------------------------------------------------------------
    def __str__(self):
        status = 'Read' if self.read else 'Unread'
        return f"[{status:<6}] From: {self.sender.name:<10} | Subject: {self.subject[:15]:<15} | Time: {self.timestamp.strftime('%Y-%m-%d %H:%M')}"

# ---------------------------------------------------------------------------
# User class: represents an email user with a name and a personal Inbox
# ---------------------------------------------------------------------------
class User:
    def __init__(self, name):
        self.name = name
        self.inbox = Inbox()

    # -----------------------------------------------------------------------
    # Create an Email and deliver it to the receiver's inbox
    # -----------------------------------------------------------------------
    def send_email(self, receiver, subject, body):
        email = Email(sender=self, receiver=receiver, subject=subject, body=body)
        receiver.inbox.receive_email(email)
        print(f'Email sent from {self.name} to {receiver.name}!\n')

    # -----------------------------------------------------------------------
    # List all emails currently in this user's inbox
    # -----------------------------------------------------------------------
    def check_inbox(self):
        print(f"\n{self.name}'s Inbox:")
        self.inbox.list_emails()

    # -----------------------------------------------------------------------
    # Open and read a specific email by its 1-based number
    # -----------------------------------------------------------------------
    def read_email(self, index):
        self.inbox.read_email(index)

    # -----------------------------------------------------------------------
    # Delete a specific email by its 1-based number
    # -----------------------------------------------------------------------
    def delete_email(self, index):
        self.inbox.delete_email(index)

# ---------------------------------------------------------------------------
# Inbox class: stores and manages a user's received emails
# ---------------------------------------------------------------------------
class Inbox:
    def __init__(self):
        self.emails = []

    # -----------------------------------------------------------------------
    # Add a newly received email to the inbox
    # -----------------------------------------------------------------------
    def receive_email(self, email):
        self.emails.append(email)

    # -----------------------------------------------------------------------
    # Print a numbered list of all emails in the inbox
    # -----------------------------------------------------------------------
    def list_emails(self):
        if not self.emails:
            print('Your inbox is empty.\n')
            return
        print('\nYour Emails:')
        for i, email in enumerate(self.emails, start=1):
            print(f'{i:>2}. {email}')

    # -----------------------------------------------------------------------
    # Display the full content of an email given its 1-based list position
    # -----------------------------------------------------------------------
    def read_email(self, index):
        if not self.emails:
            print('Inbox is empty.\n')
            return
        actual_index = index - 1
        if actual_index < 0 or actual_index >= len(self.emails):
            print('Invalid email number.\n')
            return
        self.emails[actual_index].display_full_email()

    # -----------------------------------------------------------------------
    # Remove an email from the inbox given its 1-based list position
    # -----------------------------------------------------------------------
    def delete_email(self, index):
        if not self.emails:
            print('Inbox is empty.\n')
            return
        actual_index = index - 1
        if actual_index < 0 or actual_index >= len(self.emails):
            print('Invalid email number.\n')
            return
        del self.emails[actual_index]
        print('Email deleted.\n')

# ---------------------------------------------------------------------------
# Main simulation: creates users, exchanges emails, and tests inbox actions
# ---------------------------------------------------------------------------
def main():
    tory = User('Tory')
    ramy = User('Ramy')
    
    tory.send_email(ramy, 'Hello', 'Hi Ramy, just saying hello!')
    ramy.send_email(tory, 'Re: Hello', 'Hi Tory, hope you are fine.')
    tory.send_email(ramy, 'Quarterly budget review', 'The meeting is moved to Friday.')
    ramy.check_inbox()
    ramy.read_email(1)
    ramy.check_inbox()
    ramy.delete_email(1)
    ramy.check_inbox()

# Run the simulation only when this file is executed directly
if __name__ == '__main__':
    main()