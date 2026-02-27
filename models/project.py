from models.task import Task

class Project:
    def __init__(self, title, description="", due_date=""):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "tasks": [task.to_dict() for task in self.tasks]
        }

    @classmethod
    def from_dict(cls, data):
        project = cls(data["title"], data["description"], data["due_date"])
        project.tasks = [Task.from_dict(t) for t in data["tasks"]]
        return project

    def __str__(self):
        return f"{self.title} (Due: {self.due_date})"