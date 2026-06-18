# Import all dependencies for the config file of firebase
import firebase_admin
from firebase_admin import credentials, firestore

# function that handles the connection to the db
def connect_db():
    # if the database has not been initialized yet, do so.
    if not firebase_admin._apps:
        # the "credential" comes from the key I got from firebase
        creds = credentials.Certificate("serviceAccountKey.json")
        firebase_admin.initialize_app(creds)
    
    # return the client for the db
    return firestore.client()