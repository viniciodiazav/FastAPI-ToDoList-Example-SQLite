from typing import Optional
from database import Base
from sqlalchemy import Column, Integer, String, Boolean
from pydantic import BaseModel, Field

class ToDo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(50), nullable=False)
    description = Column(String(100), nullable=False)
    priority = Column(Integer, nullable=False)
    completed = Column(Boolean, nullable=False, default=False)

class ToDoRequest(BaseModel):
    id: Optional[int] = None
    title: str = Field(min_length=3, max_length=50)
    description: str = Field(min_length=3, max_length=100)
    priority: int = Field(gt=0, lt=6)
    completed: Optional[bool] = False

    model_config = {
        "json_schema_extra" :{
            "example":{
                "title": "Title of the todo",
                "description": "Description of the todo",
                "priority": 1,
                "completed": False,
            }
        }
    }