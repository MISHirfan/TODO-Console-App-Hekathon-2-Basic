"""
Task model representing a single todo item
"""

class Task:
    def __init__(self, task_id, description, status="pending"):
        """
        Initialize a Task object
        
        Args:
            task_id (int): Unique identifier for the task
            description (str): Description of the task
            status (str): Current status of the task ("pending" or "completed")
        """
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")
        
        if status not in ["pending", "completed"]:
            raise ValueError("Status must be either 'pending' or 'completed'")
        
        self.id = task_id
        self.description = description.strip()
        self.status = status
    
    def to_dict(self):
        """
        Convert the Task object to a dictionary representation
        
        Returns:
            dict: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "description": self.description,
            "status": self.status
        }
    
    def __str__(self):
        """
        String representation of the task
        """
        return f"[{self.status}] {self.description} (ID: {self.id})"