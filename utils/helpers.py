def find_user(users, name):
    for user in users:
        if user.name == name:
            return user
    return None


def find_project(user, title):
    for project in user.projects:
        if project.title == title:
            return project
    return None


def find_task(project, title):
    for task in project.tasks:
        if task.title == title:
            return task
    return None