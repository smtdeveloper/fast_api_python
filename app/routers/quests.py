from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select
from ..db import get_session
from ..models import Quest

router = APIRouter(prefix="/quests", tags=["Quests"])

@router.post("/", response_model=Quest, status_code=201)
def create(q: Quest, session: Session = Depends(get_session)):
    session.add(q); session.commit(); session.refresh(q); return q

@router.get("/", response_model=list[Quest])
def list_all(category_id: int | None = Query(None),
             session: Session = Depends(get_session)):
    stmt = select(Quest)
    if category_id: stmt = stmt.where(Quest.category_id == category_id)
    return session.exec(stmt).all()

@router.get("/{qid}", response_model=Quest)
def get(qid: int, session: Session = Depends(get_session)):
    q = session.get(Quest, qid)
    if not q: raise HTTPException(404, "Quest not found")
    return q

@router.put("/{qid}", response_model=Quest)
def update(qid: int, body: Quest, session: Session = Depends(get_session)):
    q = session.get(Quest, qid)
    if not q: raise HTTPException(404, "Quest not found")
    q.title, q.description, q.category_id = body.title, body.description, body.category_id
    session.add(q); session.commit(); session.refresh(q); return q

@router.delete("/{qid}", status_code=204)
def delete(qid: int, session: Session = Depends(get_session)):
    q = session.get(Quest, qid)
    if q: session.delete(q); session.commit()
