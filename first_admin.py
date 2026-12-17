from getpass import getpass

from dotenv import load_dotenv

import access
from crm import db

if __name__ == "__main__":
    load_dotenv()
    c = db()
    access.init(c)
    if c.execute("select 1 from staff").fetchone():
        raise SystemExit("Setup closed. Sign in to manage users.")
    print("LeadPilot AI | First administrator")
    name = input("Display name: ")
    email = input("Work email: ")
    while True:
        password = getpass("New passphrase (15+ characters, hidden): ")
        if password != getpass("Confirm passphrase: "):
            print("Passphrases differ. Try again.")
            continue
        try:
            access.create(c, None, name, email, access.ADMIN, password)
            print("Account created. Sign in at http://127.0.0.1:8501")
            break
        except ValueError as ex:
            print(ex)
            if "passphrase" not in str(ex):
                break
