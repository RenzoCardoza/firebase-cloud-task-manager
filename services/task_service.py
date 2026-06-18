# import date time to be used in the task operations
from datetime import datetime
# import the connection client to firebase and the field filter
from config.firebase_config import connect_db
from google.cloud.firestore_v1 import FieldFilter

# class to create instance of a service for task management
class TaskService:
    # initialize the new instance
    def __init__(self):
        self.db = connect_db()
        self.tasks_collection = self.db.collection("tasks")

    # method that handles creating a new task
    def create_task(self, user_id, title, description):
        # validate the data from the input, there cannot be any missing fields
        if not user_id:
            raise ValueError("User is required")
        
        if not title.strip():
            raise ValueError("Every Task must have a title")
        
        if not description.strip():
            raise ValueError("Task description is required")

        # use a dictionary to store the data from the input
        task_data = {
            "user_id": user_id,
            "title": title,
            "description": description,
            "status": "pending",
            "created_at": datetime.now()
        }

        # add the data to the tasks collection
        update_time, document_ref = self.tasks_collection.add(task_data)

        # return the data from the task after success
        # ** means to unpack - so in order words it will unpack the data and assign it accordingly
        return {    
            "id": document_ref.id,
            **task_data
        }
    
    # another rule for my app is that only the user is allowed to check their own tasks
    # function that get the tasks by the user 
    def get_tasks_by_user(self, user_id):
        # if user does not exists or is logged, raise error
        if not user_id:
            raise ValueError("User is required.")

        # get the tasks from the collection checking that id from users matches the user id on tasks
        tasks = (
            self.tasks_collection
            .where(filter=FieldFilter("user_id", "==", user_id))
            .stream()
        )

        # empty array to store tasks later
        task_list = []

        # loop through every task and turn it into dictionary, then add it to the list
        for task in tasks:
            task_data = task.to_dict()

            task_list.append({
                "id": task.id,
                "user_id": task_data["user_id"],
                "title": task_data["title"],
                "description": task_data["description"],
                "status": task_data["status"],
                "created_at": task_data["created_at"]
            })

        # return the list
        return task_list