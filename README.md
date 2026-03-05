This is a project tracker created with python language .
with database.json

 # git clone  Github link 
 

# cd project-tracker-cli

# creeate the virtual environment 
   python3 -m venv .venv

 # Activate the environment 
    source .venv/bin/activate

# Install the dependancies 
   pip install rich


# run the application
    python main.py

# CLI Commands 

 # Create a new user 
   python main.py add-user --name "Ron" --email "ron@email.com"

# Create project under a userr 
  python main.py add-project --user "Ron" --title "Project Tracker"

# Add a task 
   python main.py add-task --user "Ron" --project "Project Tracker" --title "Implement CLI" --assigned "Ron"

# Assign a task
   python main.py add-task --user "Ron" --project "Project Tracker" --title "Write CLI code" --assigned "Ron"


# Complete task 
   python main.py complete-task --user "Ron" --project "Project Tracker" --title "Implement CLI"

# To check the number of users 
     python main.py list-users