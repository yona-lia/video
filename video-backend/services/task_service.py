import uuid
from dataclasses import dataclass, asdict
from typing import Dict, Optional


@dataclass
class Task:
    id: str
    status: str          # pending/running/success/fail
    message: str = ""
    output: Optional[str] = None


_TASKS: Dict[str, Task] = {}


def create_task() -> Task:
    tid = str(uuid.uuid4())
    t = Task(id=tid, status="pending", message="任务已创建")
    _TASKS[tid] = t
    return t


def update_task(task_id: str, status: str, message: str = "", output: Optional[str] = None) -> Task:
    t = _TASKS.get(task_id)
    if not t:
        raise KeyError("task not found")
    t.status = status
    if message:
        t.message = message
    if output:
        t.output = output
    return t


def get_task(task_id: str) -> Optional[dict]:
    t = _TASKS.get(task_id)
    return asdict(t) if t else None
