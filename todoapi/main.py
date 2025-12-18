from typing import List
from fastapi import FastAPI, HTTPException
from model import Todo
from mongoclient import db, collection
from fastapi.encoders import jsonable_encoder
from helper import todo_helper

app = FastAPI(title="Todo Api")

@app.get("/todos", response_model=List[Todo], summary="Retrieve all todos")
def read_todos():
    todos = collection.find()
    return [todo_helper(todo) for todo in todos]

@app.get("/todos/{name}", response_model=Todo, summary="Retrieve todo by name")
def read_by_name(name: str):
    item = collection.find_one({"name": name})
    if not item:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo_helper(item)

@app.post("/addtodo", response_model=Todo, status_code=201, summary="Create a new todo")
def add_todos(todo_item: Todo):
    todo_data = jsonable_encoder(todo_item)
    added_item = collection.insert_one(todo_data)
    created_todo = collection.find_one({"_id": added_item.inserted_id})
    return todo_helper(created_todo)

@app.delete("/todos/{name}", response_model=dict, summary="Delete todo by name")
def delete_todo(name: str):
    item = collection.find_one_and_delete({"name": name})
    if not item:
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"detail": "Item deleted"}

@app.put("/todos/{name}", response_model=Todo, summary="Update todo by name")
def update_todo(name: str, todo: Todo):
    update_data = jsonable_encoder(todo)
    result = collection.update_one(
        {"name": name},
        {"$set": update_data}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail=f"Todo with name '{name}' not found")
    updated_item = collection.find_one({"name": name})
    return todo_helper(updated_item)

@app.get("/")
def main():
    return {"success":"true"}