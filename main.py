#import task and auth services - to handle operations
from services.auth_service import AuthService
from services.task_service import TaskService
from utils.credentials import get_credentials

# create new instances of the services to be called later by user interaction
auth_service = AuthService()
task_service = TaskService()

# My app will have a simple CLI interface -
# simple function to hold the menu options
def show_main_menu():
    print("\n=== Cloud Task Manager ===")
    print("1. Register")
    print("2. Login")
    print("3. Exit")

# task menu function 
def show_task_menu():
    print("\n=== Task Menu ===")
    print("1. Create Task")
    print("2. View My Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Logout")

## TASK RELATED FUNCTIONS

# small aid function for displaying tasks
def display_task(task):
    print("\n--------------------")
    print(f"ID: {task['id']}")
    print(f"Title: {task['title']}")
    print(f"Description: {task['description']}")
    print(f"Status: {task['status']}")
    print(f"Created At: {task['created_at']}")
    print("--------------------")

# create task function to call on task menu -- connects to task service
def create_task(current_user):
    # get task data from input
    title = input("Enter task title: ")
    description = input("Enter task description: ")

    try:
        # call the task service to create a task
        task = task_service.create_task(
            current_user["id"],
            title,
            description
        )

        # display success mesagge and print the task info
        print("Task created successfully:")
        display_task(task)

    # catch any error and display it to terminal
    except ValueError as error:
        print(error)

# view task for current user function -- connect to the task service
def view_tasks(current_user):
    try:
        # get the tasks by the user id
        tasks = task_service.get_tasks_by_user(current_user["id"])

        # if there are no tasks, display a message
        if len(tasks) == 0:
            print("There are no tasks found for this user")
            # end function 
            return
        
        # loop through the tasks to print them to the terminal
        for task in tasks:
            display_task(task)
        
    # catch any error and display it
    except ValueError as error:
        print(error)

# update a task function -- connects to the task service 
def update_task(current_user):
    # get the task id to update through user input
    task_id = input("Enter task ID: ").strip()

    # input for data to be updated - message for UI 
    print("Leave blank if you do not want to update a field.")

    title = input("New title: ").strip()
    description = input("New description: ").strip()
    status = input("New status pending/completed: ").strip()

    # validate that status is only two options -- otherwise cancel operation
    if status and status not in ["pending", "completed"]:
        print("Status only can be pending or completed")
        return

    try:
        # call the task service and update the task using the task data
        updated_task = task_service.update_task(
            current_user["id"],
            task_id,
            title=title if title else None,
            description=description if description else None,
            status=status if status else None
        )

        # send success message!
        print("Task updated successfully:")
        display_task(updated_task)

    # catch any error and display it
    except ValueError as error:
        print(error)

# delete a task -- connect to the task service
def delete_task(current_user):
    # read the task id from the user
    task_id = input("Enter task ID to delete: ").strip()

    # add a confirmation before deletion
    confirmation = input("Are you sure? (y/n): ").lower()

    # if something rather than yes was selected - cancel operation
    if confirmation != "y":
        return 

    try:
        # connect to service and delete the task with the id
        deleted_task = task_service.delete_task(
            current_user["id"],
            task_id
        )

        # success message!
        print("Task deleted successfully:")
        display_task(deleted_task)

    # catch any error and disply to the terminal
    except ValueError as error:
        print(error)

# display the task meny --- this is only accesible after user logged in
def task_menu(current_user):
    while True:
        show_task_menu()

        # read input selection from user
        choice = input("Choose an option: ")

        # option 1 is to create task - call the create task function
        if choice == "1":
            create_task(current_user)

        # option 2 is to retrieve all tasks for logged user. -- call view tasks function
        elif choice == "2":
            view_tasks(current_user)

        # option 3 will call the update function. -- call the update task function
        elif choice == "3":
            update_task(current_user)

        # option 4 will call the delete function 
        elif choice == "4":
            delete_task(current_user)

        elif choice == "5":
            print("Logging out...")
            break
        
        # if no valid option was selected return user to same menu
        else:
            print("Invalid option.")

## AUTHENTICATION FUNCTIONS - register and login

# register function that will get called when user chooses to register
def register():
    # get credentials
    username, password = get_credentials()

    try:
        # use the auth service to register an user to the db
        user = auth_service.register_user(username, password)
        # log message if everything was successful
        print(f"User registered successfully: {user['username']}")

    # catch ant value error and then log it to the console
    except ValueError as error:
        print(error)

# login function gets called as option 2 for the selection and will authorize user to manage tasks
def login():
    # get user credentials
    username, password = get_credentials()

    try:
        # use the authservice to login the user
        user = auth_service.login_user(username, password)
        # log a welcome message to the terminal
        print(f"Welcome {user['username']}!")
        
        return user

    # catch any value errors and log them to the terminal, also return no user (None)    
    except ValueError as error:
        print(error)
        return None

# main function for my app
def main():
    # keep the app running as long the user is using it
    while True:
        # display the menu from function above
        show_main_menu()

        # read user data into a variable
        choice = input("Choose an option: ")
        
        # number 1 equals to register a new user - call the register function
        if choice == "1":
            register()

        # number 2 equals to login - call login function that returns an user
        elif choice == "2":
            # current user will allow me to access the id and do operations required for task management
            current_user = login()

            # after successful login - display the task menu
            if current_user:
                task_menu(current_user)

        elif choice == "3":
            print("Goodbye!")
            break
        
        # if the user selects something that is not a valid just redirect him to the start again
        else:
            print("Invalid option. Try again.")

# call the main function to start the program.
main()