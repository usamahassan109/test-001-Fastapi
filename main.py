from fastapi import FastAPI, APIRouter, HTTPException
from configuration import collection  # make sure configuration.py file exists
from database.todo_model import Todo
from database.schema import all_task_data

app = FastAPI()
router = APIRouter()


@router.get("/")
async def get_all_todos():
    try:
        data = collection.find()
        return all_task_data(data)
    except Exception as e:
        return HTTPException(status_code=500, detail=f"Error fetching todos: {e}")


@router.post("/")
async def create_task(new_task: Todo):
    try:
        resp = collection.insert_one(new_task.dict())  # convert Pydantic model to dict
        return {
            "status_code": 200,
            "id": str(resp.inserted_id)  # inserted_id is ObjectId
        }
    except Exception as e:
        return HTTPException(status_code=500, detail=f"Error creating task: {e}")


app.include_router(router)
