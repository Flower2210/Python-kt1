from fastapi import APIRouter, HTTPException
from models.task import Task, TaskOut

router = APIRouter(prefix="/tasks", tags=["tasks"])

tasks_db: list[dict] = []
next_id = 1


def _seed():
    global next_id
    if tasks_db:
        return
    tasks_db.append(
        {
            "id": 1,
            "title": "Подготовить отчёт",
            "description": "Квартальный отчёт по проекту",
            "is_completed": False,
            "category": {"name": "Работа", "color": "blue"},
            "internal_note": "срочно для руководителя",
        }
    )
    tasks_db.append(
        {
            "id": 2,
            "title": "Сдать КТ1",
            "description": "FastAPI + CORS + Pydantic",
            "is_completed": False,
            "category": {"name": "Учёба", "color": "green"},
            "internal_note": "проверить через /docs",
        }
    )
    next_id = 3


_seed()


@router.get("/", response_model=list[TaskOut])
def list_tasks():
    return tasks_db


@router.post("/", response_model=TaskOut)
def create_task(item: Task):
    global next_id
    row = item.model_dump()
    row["id"] = next_id
    next_id += 1
    tasks_db.append(row)
    return row


@router.get("/{task_id}", response_model=TaskOut)
def get_task(task_id: int):
    for row in tasks_db:
        if row["id"] == task_id:
            return row
    raise HTTPException(status_code=404, detail="Задача не найдена")
