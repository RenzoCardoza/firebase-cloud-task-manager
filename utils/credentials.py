# get pass function allows to hide password when typing it on the terminal
from getpass import getpass

# helper function to ask user for credentials either for registering or login
def get_credentials():
    # username and password through input
    username = input("Enter Username: ").strip()
    password = getpass("Enter Password: ")

    # return them to be used on the register and login functions
    return username, password