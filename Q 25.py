#Create a password checking system that keeps asking until the correct password is entered.

while True:
    password = input("Enter password: ")

    if password == "python123":
        print("Correct Password")
        break