class TaskManager:
    def __init__(self):
        self.tasks = []

    def addTask(self, title, priority):
        task = {"title": title, "priority": priority}
        self.tasks.append(task)
        return task
