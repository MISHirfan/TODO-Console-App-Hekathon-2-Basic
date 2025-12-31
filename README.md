# TODO Console Application - Hekathon 2 Basic

This is a console-based todo application built as part of Hekathon 2. The application allows users to manage tasks through a command-line interface with in-memory storage.

## Features

- Add new tasks with descriptions
- View all tasks with their status
- Update task status (mark as completed)
- Delete tasks
- Robust error handling and user-friendly messages

## Technologies Used

- Python 3.8+
- No external dependencies (pure Python)
- In-memory storage only

## Commands

- `add "task description"` - Add a new task with the specified description
- `list` - Display all tasks with their ID and status
- `complete <task_id>` - Mark a task as completed (replace <task_id> with the actual number)
- `delete <task_id>` - Remove a task from the list (replace <task_id> with the actual number)
- `help` - Show available commands
- `exit` - Quit the application

## Project Structure

```
hekathon-2-TODO/
├── src/
│   ├── models/
│   │   └── task.py
│   ├── services/
│   │   └── task_service.py
│   ├── cli/
│   │   └── interface.py
│   ├── storage/
│   │   └── in_memory_storage.py
│   └── utils/
│       └── error_handler.py
├── specs/
│   └── 1-console-todo-app/
│       ├── spec.md
│       ├── plan.md
│       ├── research.md
│       ├── data-model.md
│       ├── quickstart.md
│       ├── tasks.md
│       └── contracts/
│           └── cli-contracts.md
└── history/
    └── prompts/
        └── ...
```

## Installation and Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/MISHirfan/TODO-Console-App-Hekathon-2-Basic.git
   ```

2. Navigate to the project directory:
   ```bash
   cd TODO-Console-App-Hekathon-2-Basic
   ```

3. Run the application:
   ```bash
   python src/todo_app.py
   ```

## Phase I Implementation

This project represents Phase I of the TODO application development, featuring:
- Console-based interface only
- In-memory storage (data is lost when application exits)
- Single-file or minimal modular Python structure
- No external libraries
- No persistence between runs