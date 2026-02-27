class Task:
    def __init__(self, title, assigned_to=None, status="Pending"):
        self.title = title
        self.assigned_to = assigned_to
        self.status = status

    def complete(self):
        self.status = "Completed"

    def to_dict(self):
        return {
            "title": self.title,
            "assigned_to": self.assigned_to,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["title"], data["assigned_to"], data["status"])

    def __str__(self):
        return f"{self.title} [{self.status}]"