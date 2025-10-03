from typing import Optional
from datetime import datetime
from sqlmodel import SQLModel, Field, Relationship

class Category(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str

    quests: list["Quest"] = Relationship(back_populates="category")

class Quest(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    description: str = ""
    category_id: int = Field(foreign_key="category.id")

    category: Optional[Category] = Relationship(back_populates="quests")
    tasks: list["Task"] = Relationship(back_populates="quest")

class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    xp: int = 10
    done: bool = False
    quest_id: int = Field(foreign_key="quest.id")

    quest: Optional[Quest] = Relationship(back_populates="tasks")

class Completion(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    task_id: int = Field(foreign_key="task.id")
    completed_at: datetime = Field(default_factory=datetime.utcnow)
