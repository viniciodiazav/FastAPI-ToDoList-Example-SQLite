from fastapi import FastAPI, Depends, HTTPException
import models
from models import ToDoRequest, ToDo
from database import engine, SessionLocal
from typing import Annotated
from sqlalchemy.orm import Session
from starlette import status

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

def getDB():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/todos", status_code=status.HTTP_200_OK)
def readAll(db: Annotated[Session, Depends(getDB)]):
    return db.query(ToDo).all()

@app.get("/todo/{id}", status_code=status.HTTP_200_OK)
def getTodoByID(id: int, db: Annotated[Session, Depends(getDB)]):
    todo = db.query(ToDo).filter(ToDo.id == id).first()
    if todo is not None:
        return todo
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")

@app.post("/todo", status_code=status.HTTP_201_CREATED)
def createTodo(todo_request: ToDoRequest, db: Annotated[Session, Depends(getDB)]):
    todo = ToDo(**todo_request.model_dump())
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo

@app.put("/todo/{id}", status_code=status.HTTP_200_OK)
def updateTodo(id: int, todo_request: ToDoRequest, db: Annotated[Session, Depends(getDB)]):
    todo = db.query(ToDo).filter(ToDo.id == id).first()
    if todo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    todo.title = todo_request.title
    todo.description = todo_request.description
    todo.priority = todo_request.priority
    todo.completed = todo_request.completed
    db.commit()
    db.refresh(todo)
    return todo

@app.delete("/todo/{id}", status_code=status.HTTP_200_OK)
def deleteTodo(id: int, db: Annotated[Session, Depends(getDB)]):
    todo = db.query(ToDo).filter(ToDo.id == id).first()
    if todo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    db.query(ToDo).filter(ToDo.id == id).delete()
    db.commit()
    return todo