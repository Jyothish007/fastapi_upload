from fastapi import APIRouter, Depends, HTTPException, status
from bson import ObjectId
from bson.errors import InvalidId
from ..database import get_db
from ..models.task_models import TaskCreate,TaskResponse,TaskUpdate

router = APIRouter(prefix="/tasks", tags=["Tasks"])

def task_serializer(task) -> dict:
    return {
        "id": str(task["_id"]),
        "title": task["title"],
        "description": task["description"],
        "completed": task["completed"]
    }

@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(task: TaskCreate, db=Depends(get_db)):
    task_dict = task.dict()
    result = await db.tasks.insert_one(task_dict)
    created_task = await db.tasks.find_one({"_id": result.inserted_id})
    return TaskResponse(**task_serializer(created_task))

@router.get("/", response_model=list[TaskResponse])
async def get_all_tasks(db=Depends(get_db)):
    tasks = []
    async for task in db.tasks.find():
        tasks.append(task_serializer(task))
    return tasks

@router.get("/{id}", response_model=TaskResponse)
async def get_task(id: str, db=Depends(get_db)):
    try:
        task = await db.tasks.find_one({"_id": ObjectId(id)})
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        return TaskResponse(**task_serializer(task))
    except InvalidId:
        raise HTTPException(status_code=400, detail="Invalid ID format")

@router.put("/{id}", response_model=TaskResponse)
async def update_task(id: str, task_update: TaskUpdate, db=Depends(get_db)):
    try:
        update_data = task_update.dict(exclude_unset=True)
        if update_data:
            result = await db.tasks.update_one({"_id": ObjectId(id)}, {"$set": update_data})
            if result.modified_count == 0:
                raise HTTPException(status_code=404, detail="Task not found")
            updated_task = await db.tasks.find_one({"_id": ObjectId(id)})
            return TaskResponse(**task_serializer(updated_task))
        raise HTTPException(status_code=400, detail="No data provided")
    except InvalidId:
        raise HTTPException(status_code=400, detail="Invalid ID format")

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(id: str, db=Depends(get_db)):
    try:
        result = await db.tasks.delete_one({"_id": ObjectId(id)})
        if result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Task not found")
        return {"message": "Task deleted"}
    except InvalidId:
        raise HTTPException(status_code=400, detail="Invalid ID format")
