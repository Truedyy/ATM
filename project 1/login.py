# Login simulation system

def login_simulation():

    correct_username = "Truedymonde"
    correct_password = "Monde2005"

username = input ("Enter your username:")
password = input ("Enter your password:")

if username or password == "incorrect" :
    print(f"(incorrect credentials)")
    