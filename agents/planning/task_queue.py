class TaskQueue:
    """
    Manages a list of tasks for sequential execution.
    """
    def __init__(self):
        self.tasks = []

    def add_tasks(self, tasks):
        """
        Adds a list of tasks to the queue.
        """
        self.tasks.extend(tasks)

    def next_task(self):
        """
        Returns the next task in the queue.
        """
        if self.tasks:
            return self.tasks.pop(0)
        return None
