"""
In-memory task storage implementation
"""

class InMemoryStorage:
    def __init__(self):
        """Initialize the in-memory storage with an empty list"""
        self.tasks = []
        self.next_id = 1
    
    def get_all_tasks(self):
        """
        Get all tasks from storage
        
        Returns:
            list: List of all tasks
        """
        return self.tasks
    
    def get_task_by_id(self, task_id):
        """
        Get a specific task by its ID
        
        Args:
            task_id (int): The ID of the task to retrieve
            
        Returns:
            Task or None: The task if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def add_task(self, task):
        """
        Add a new task to storage
        
        Args:
            task: The task object to add
        """
        self.tasks.append(task)
    
    def update_task(self, task):
        """
        Update an existing task in storage
        
        Args:
            task: The updated task object
        """
        for i, existing_task in enumerate(self.tasks):
            if existing_task.id == task.id:
                self.tasks[i] = task
                return
    
    def delete_task(self, task_id):
        """
        Delete a task from storage by its ID
        
        Args:
            task_id (int): The ID of the task to delete
        """
        self.tasks = [task for task in self.tasks if task.id != task_id]
    
    def generate_next_id(self):
        """
        Generate the next unique ID for a task
        
        Returns:
            int: The next available ID
        """
        next_id = self.next_id
        self.next_id += 1
        return next_id