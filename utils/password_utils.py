# import bcrypt to use it for secure passwords
import bcrypt

# function to hash the password and avoiding storing plain text passwords
def hash_password(password):
    # hashing config 
    password_bytes = password.encode("utf-8")
    salt = bcrypt.gensalt()
    # hash the password using the "salt" with the passwordbytes
    hashed_password = bcrypt.hashpw(password_bytes, salt)

    # return the hashed password - also decode to return a string
    return hashed_password.decode("utf-8")


# function to check if passwords match for authentication
def check_password(password, hashed_password):
    # turn into bytes
    password_bytes = password.encode("utf-8")
    hashed_bytes = hashed_password.encode("utf-8")

    # return the result
    return bcrypt.checkpw(password_bytes, hashed_bytes)