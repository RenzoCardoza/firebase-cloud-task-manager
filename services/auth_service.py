# import dependencies as well as fieldfilter that firebase uses for specific searches.
from google.cloud.firestore_v1 import FieldFilter
from config.firebase_config import connect_db
from utils.password_utils import hash_password, check_password

# class to create a instance of a service that will take care of register and login
class AuthService:
    # initialize instance - db being firebase and the collection for users
    def __init__(self):
        self.db = connect_db()
        self.users_collection = self.db.collection("users")

    # helper function/method to find users - if found turn it into a dictionary, else return nothing (none)
    def _find_user_by_username(self, username):
        # get data where matches the same username as the parameter
        users = (
            self.users_collection
            .where(filter=FieldFilter("username", "==", username))
            .stream()
        )
        # return data as a dictionary
        for user in users:
            user_data = user.to_dict()
            user_data["id"] = user.id
            return user_data
        # if it was not found return none
        return None
    
    # method that handles registering an user
    def register_user(self, username, password):
        # use helper method to find the an exisiting user by the username provided
        existing_user = self._find_user_by_username(username)
        
        # I won't allow duplicates so reject operation when username is duplicated
        if existing_user:
            raise ValueError("Username already exists.")

        # hash plain text password to store later to the db
        hashed_password = hash_password(password)

        # organize data to store
        user_data = {
            "username": username,
            "password": hashed_password
        }

        # add new user doc to db
        new_user_ref = self.users_collection.add(user_data)

        # return the results of the operation
        return {
            "id": new_user_ref[1].id,
            "username": username
        }
    
    # method that handles the login for an user
    def login_user(self, username, password):
        # user helper method to find the user that wants to login
        user = self._find_user_by_username(username)
        
        # if user is not found then raise error
        if not user:
            raise ValueError("Invalid username or password.")

        # since password is not stored in plain text use function to check if password stored matches input
        password_matches = check_password(
            password,
            user["password"]
        )

        # if there is no match, raise error
        if not password_matches:
            raise ValueError("Invalid username or password.")

        # after successful login, return the user without the password
        return {
            "id" : user["id"],
            "username" : user["username"]
        }