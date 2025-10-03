from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import select
from sqlmodel import Session
from ..db import get_session
from ..models import Category

router = APIRouter(prefix="/categories", tags=["Categories"])

@router.post("/", response_model=Category, status_code=201)
def create(cat: Category, session: Session = Depends(get_session)):
    session.add(cat); session.commit(); session.refresh(cat)
    return cat

@router.get("/", response_model=list[Category])
def list_all(session: Session = Depends(get_session)):
    return session.exec(select(Category)).all()

@router.get("/{cat_id}", response_model=Category)
def get(cat_id: int, session: Session = Depends(get_session)):
    cat = session.get(Category, cat_id)
    if not cat: raise HTTPException(404, "Category not found")
    return cat

@router.put("/{cat_id}", response_model=Category)
def update(cat_id: int, body: Category, session: Session = Depends(get_session)):
    cat = session.get(Category, cat_id)
    if not cat: raise HTTPException(404, "Category not found")
    cat.name = body.name
    session.add(cat); session.commit(); session.refresh(cat)
    return cat

@router.delete("/{cat_id}", status_code=204)
def delete(cat_id: int, session: Session = Depends(get_session)):
    cat = session.get(Category, cat_id)
    if cat: session.delete(cat); session.commit()
