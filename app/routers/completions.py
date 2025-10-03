from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from ..db import get_session
from ..models import Completion, Task

router = APIRouter(prefix="/completions", tags=["Completions"])

@router.post("/{task_id}", response_model=Completion, status_code=201)
def complete(task_id: int, session: Session = Depends(get_session)):
    task = session.get(Task, task_id)
    if not task: raise HTTPException(404, "Task not found")
    comp = Completion(task_id=task_id)
    task.done = True
    session.add(comp); session.add(task); session.commit(); session.refresh(comp)
    return comp

@router.get("/", response_model=list[Completion])
def list_all(session: Session = Depends(get_session)):
    return session.exec(select(Completion)).all()
