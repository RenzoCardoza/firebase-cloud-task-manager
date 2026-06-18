# import dependencies as well as the client for firebase
from config.firebase_config import connect_db


# connection test
fireDb = connect_db()

# log message if successful
print("Connected to Firestore successfully!")