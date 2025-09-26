from fastapi import FastAPI, APIRouter, HTTPException
from configuration import collection  # make sure configuration.py file exists
from database.todo_model import Todo
from database.schema import all_task_data
from bson.objectid import ObjectId
from datetime import datetime

app = FastAPI()
router = APIRouter()


@router.get("/")
async def get_all_todos():
    try:
        data = collection.find({"is_deleted":False})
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
@router.put("/{task_id}")
async def update_task(task_id:str,updated_task:Todo):
  try:
      id = ObjectId(task_id)
      exesting_task=collection.find_one({"_id":id,"is_deleted":False})
      if not exesting_task:
        return HTTPException(status_code=404, detail=f"Task does not exist")
      update_task.updated_at=(datetime.timestamp(datetime.now()))
      resp=collection.update_one({"_id":id},{"$set":dict(updated_task)})
      return {"status_code":200,
            "message":"task updated successfully"}# inserted_id is ObjectId
  except Exception as e:
        return HTTPException(status_code=500, detail=f"Error creating task: {e}")
@router.delete("/{task_id}")
async def delete_task(task_id:str):
  try:
      id = ObjectId(task_id)
      exesting_task=collection.find_one({"_id":id,"is_deleted":False})
      if not exesting_task:
        return HTTPException(status_code=404, detail=f"Task does not exist")
      resp = collection.update_one({"_id": id}, {"$set": {"is_deleted": True}})
      return {"status_code":200,
            "message":"task deleted successfully"}# inserted_id is ObjectId
  except Exception as e:
        return HTTPException(status_code=500, detail=f"Error creating task: {e}")

app.include_router(router)
