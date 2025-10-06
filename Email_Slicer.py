def email_slicer(email):
    try:
        username, domain = email.split('@')
        return username, domain
    except ValueError:
        return None, None

def main():
    print("Welcome to the Email Slicer!")
    emails = []
    usernames = []
    domains = []

    while True:
        email = input("Enter your email (or type 'exit' to quit): ")
        if email.lower() == 'exit':
            print("Exiting the program. Goodbye!")
            break
        username, domain = email_slicer(email)
        if username and domain:
            emails.append(email)
            usernames.append(username)
            domains.append(domain)
            print(f"Username: {username}")
            print(f"Domain: {domain}")
        else:
            print("Invalid email format. Please try again.")

    print("\nSummary of entered emails:")
    for i in range(len(emails)):
        print(f"Email: {emails[i]}, Username: {usernames[i]}, Domain: {domains[i]}")

if __name__ == "__main__":
    main()