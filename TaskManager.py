class TaskManager:
    def __init__(self):
        self.tasks = []

    def addTask(self, title, priority):
        task = {"title": title, "priority": priority}
        self.tasks.append(task)
        return task

 	def deleteTask(self, task_id):
        
        	if 0 <= task_id < len(self.tasks):
            		return self.tasks.pop(task_id)
        	return None
