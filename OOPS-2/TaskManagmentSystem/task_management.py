from typing import List, Dict
from enum import Enum
import threading

class User:
    def __init__(self, id: str, name: str, email: str) -> None:
        self.id = id 
        self.name = name 
        self.email = email 

class Priority(Enum):
    LOW = 1
    MEDUIM = 2
    HIGH = 3

class TaskStatus(Enum):
    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    DONE = "DONE"


class Task:
    def __init__(self, task_id: str, title: str, priority: Priority, created_by: User, due_date: str):
        self.task_id = task_id
        self.title = title
        self.priority = priority
        self.created_by = created_by
        self.due_date = due_date
        self.assigned_to: User | None = None
        self.status = TaskStatus.PENDING
        self.comment = None



class TaskUpdate:
    def __init__(self, title: str = None, priority: Priority = None, due_date: str = None, comment: str = None, assigned_to: User = None, status: str = None):
        self.title = title
        self.priority = priority
        self.due_date = due_date
        self.comment = comment
        self.assigned_to = assigned_to
        self.status = status

class TaskManagementSystem:
    def __init__(self):
        self.tasks: Dict[str, Task] = {}
        self.user_tasks: Dict[str, List[Task]] = {}
        self.lock = threading.Lock()

    def add_task(self, task: Task):
        with self.lock:
            self.tasks[task.task_id] = task

    def assign_task(self, task_id: str, user: User):
        with self.lock:
            task = self.tasks.get(task_id)
            if not task:
                return

            task.assigned_to = user
            self.user_tasks.setdefault(user.id, []).append(task)

    def update_task(self, task_id: str, update: TaskUpdate):
        with self.lock:
            task = self.tasks.get(task_id)
            if not task:
                return

            if update.title:
                task.title = update.title
            if update.priority:
                task.priority = update.priority
            if update.due_date:
                task.due_date = update.due_date
            if update.comment:
                task.comment = update.comment
            if update.status:
                task.status = update.status
            if update.assigned_to:
                self.assign_task(task_id, update.assigned_to)

    def delete_task(self, task_id: str):
        with self.lock:
            self.tasks.pop(task_id, None)

    def filter_by_due_date(self) -> List[Task]:
        return sorted(self.tasks.values(), key=lambda t: t.due_date)

    def filter_by_priority(self) -> List[Task]:
        return sorted(self.tasks.values(),
                      key=lambda t: t.priority.value,
                      reverse=True)

    def get_tasks_for_user(self, user: User) -> List[Task]:
        return self.user_tasks.get(user.id, [])



 


            


    



        



        