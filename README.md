# Overview

For this project, I aimed to practice and learn to interact with a cloud database using Python. My main objective was to familiarize myself with the common practices for 
querying and interacting with a cloud database. In my own path to become a full stack developer, it is essential for me to learn and practice interactions with data stored
on the cloud.

I wrote a simple Python program with a simple command line interface that connects to a Firestore database on Firebase. The app is a cloud task manager; therefore, users can 
register and log in to create tasks, update their status or delete them once they are completed. I implemented authentication and authorization for this project as users can
only manage tasks created by themselves. tasks do have unique IDs and are tied to the user's ID. Therefore, only the authorized users can manage their tasks. To use the program is simple clone the repository, then create a firebase account and a firestore database. After that create a JSON access key (Service account key) and copy that into your local files for the repository. Then run the main.py and done! You wil be able to register creating your own username and password and then manage your tasks.

My main objective was to practice writing an app that can interact with a cloud database similar to MongoDB as it is a core skill for a fullstack developer. I also wanted to practice designing authorization and authentication through simple means. Finally, I desired to challenge myself to use another language that I had not used for several years which is Python.

{Provide a link to your YouTube demonstration. It should be a 4-5 minute demo of the software running, a walkthrough of the code, and a view of the cloud database.}

[Software Demo Video](http://youtube.link.goes.here)

# Cloud Database

This project uses Google Firestore, which is a cloud NoSQL (similar to MongoDB) database provided by Firebase.

My database consists on two collections:
- users 
- tasks

The users collection stores the data from registered users, mainly storing their username and a hashed password as to avoid storing passwords in plain text. Each of the documents created by Firestore contain an unique ID.

The tasks collection store the tasks information and data which includes fields like title, description, the id of the user who created such task, etc.

I designed both collections to have the relationship established through the user_id field on every task document. Therefore, an user can have many tasks; meanwhile, a task can only belong to one user at a time.

# Development Environment

- VSCode
- Python
- Firestore database on Firebase
- firebase-admin
- bcrypt

For this project I used Python 3.9, though it has some warnings due to being old version firestore still supports it.

# Useful Websites

- [Python Official Documentation](https://docs.python.org/3.9/installing/index.html)
- [bcrypt for Python: docs](https://pypi.org/project/bcrypt/)
- [Firestore documentation](https://firebase.google.com/docs/firestore)
- [Code Refactoring: code practices](https://www.freecodecamp.org/news/best-practices-for-refactoring-code/)
- [Exception Handling](https://www.w3schools.com/python/ref_exception_valueerror.asp)


# Future Work


- Refactor code into separate files for some tasks functions that are on the main file right now
- Modify the Command Line interface to make it better and more appealing
- Add a feature for the user to update deadlines for tasks
