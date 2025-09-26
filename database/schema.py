'''def individual_data (todo):
   return
   {
        "id":str (todo["_id"]),   #first we have id in mongoDb as id object
        "title":todo["title"],
        "description":todo["description"],
        "status":todo["is_completed"]
    }

def all_task_ data(todos):
    return [individual_data(todo) for todo in todos]'''

def individual_data(todo):
    return {
        "id": str(todo.get("_id")),
        "title": todo.get("title"),
        "description": todo.get("description"),
        "status": todo.get("is_completed", False)
    }

def all_task_data(todos):
    return [individual_data(todo) for todo in todos]

