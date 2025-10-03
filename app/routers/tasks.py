from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select
from ..db import get_session
from ..models import Task

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/", response_model=Task, status_code=201)
def create(t: Task, session: Session = Depends(get_session)):
    session.add(t); session.commit(); session.refresh(t); return t

@router.get("/", response_model=list[Task])
def list_all(quest_id: int | None = Query(None),
             done: bool | None = Query(None),
             session: Session = Depends(get_session)):
    stmt = select(Task)
    if quest_id is not None: stmt = stmt.where(Task.quest_id == quest_id)
    if done is not None: stmt = stmt.where(Task.done == done)
    return session.exec(stmt).all()

@router.patch("/{tid}/toggle", response_model=Task)
def toggle(tid: int, session: Session = Depends(get_session)):
    t = session.get(Task, tid)
    if not t: raise HTTPException(404, "Task not found")
    t.done = not t.done
    session.add(t); session.commit(); session.refresh(t); return t

@router.put("/{tid}", response_model=Task)
def update(tid: int, body: Task, session: Session = Depends(get_session)):
    t = session.get(Task, tid)
    if not t: raise HTTPException(404, "Task not found")
    t.title, t.xp, t.done, t.quest_id = body.title, body.xp, body.done, body.quest_id
    session.add(t); session.commit(); session.refresh(t); return t

@router.delete("/{tid}", status_code=204)
def delete(tid: int, session: Session = Depends(get_session)):
    t = session.get(Task, tid)
    if t: session.delete(t); session.commit()
