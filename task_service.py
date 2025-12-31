"""
Task service handling business logic for task operations
"""
from src.models.task import Task
from src.storage.in_memory_storage import InMemoryStorage


class TaskService:
    def __init__(self):
        """Initialize the task service with in-memory storage"""
        self.storage = InMemoryStorage()
    
    def add_task(self, description):
        """
        Add a new task with the provided description
        
        Args:
            description (str): Description of the task to add
            
        Returns:
            Task: The created task object
        """
        task_id = self.storage.generate_next_id()
        task = Task(task_id, description, "pending")
        self.storage.add_task(task)
        return task
    
    def list_tasks(self):
        """
        List all tasks
        
        Returns:
            list: List of all tasks
        """
        return self.storage.get_all_tasks()
    
    def update_task_status(self, task_id, new_status):
        """
        Update the status of a task
        
        Args:
            task_id (int): ID of the task to update
            new_status (str): New status ("pending" or "completed")
            
        Returns:
            bool: True if update was successful, False otherwise
        """
        task = self.storage.get_task_by_id(task_id)
        if task:
            task.status = new_status
            self.storage.update_task(task)
            return True
        return False
    
    def delete_task(self, task_id):
        """
        Delete a task by its ID
        
        Args:
            task_id (int): ID of the task to delete
            
        Returns:
            bool: True if deletion was successful, False otherwise
        """
        task = self.storage.get_task_by_id(task_id)
        if task:
            self.storage.delete_task(task_id)
            return True
        return False