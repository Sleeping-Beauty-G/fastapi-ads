from fastapi import FastAPI, HTTPException, Depends, Query
from sqlalchemy.orm import Session
from database import SessionLocal, Advertisement
import schemas
from typing import List, Optional
from datetime import datetime

app = FastAPI(title="Advertisement Service API")

# Dependency для сессии БД
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ➕ Создание объявления
@app.post("/advertisement", response_model=schemas.AdvertisementOut)
def create_ad(ad: schemas.AdvertisementCreate, db: Session = Depends(get_db)):
    db_ad = Advertisement(**ad.model_dump())
    db.add(db_ad)
    db.commit()
    db.refresh(db_ad)
    return db_ad


# 🔍 Получение по ID
@app.get("/advertisement/{ad_id}", response_model=schemas.AdvertisementOut)
def get_ad(ad_id: int, db: Session = Depends(get_db)):
    ad = db.get(Advertisement, ad_id)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return ad


# ✏️ Обновление объявления
@app.patch("/advertisement/{ad_id}", response_model=schemas.AdvertisementOut)
def update_ad(ad_id: int, ad_update: schemas.AdvertisementUpdate, db: Session = Depends(get_db)):
    ad = db.get(Advertisement, ad_id)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    for key, value in ad_update.model_dump(exclude_unset=True).items():
        setattr(ad, key, value)
    db.commit()
    db.refresh(ad)
    return ad


# ❌ Удаление объявления
@app.delete("/advertisement/{ad_id}")
def delete_ad(ad_id: int, db: Session = Depends(get_db)):
    ad = db.get(Advertisement, ad_id)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    db.delete(ad)
    db.commit()
    return {"status": "deleted"}


# 🔎 Поиск объявлений
@app.get("/advertisement", response_model=List[schemas.AdvertisementOut])
def search_ads(
    title: Optional[str] = None,
    description: Optional[str] = None,
    author: Optional[str] = None,
    is_cash: Optional[bool] = None,
    created_after: Optional[datetime] = None,
    created_before: Optional[datetime] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Advertisement)
    if title:
        query = query.filter(Advertisement.title.ilike(f"%{title}%"))
    if description:
        query = query.filter(Advertisement.description.ilike(f"%{description}%"))
    if author:
        query = query.filter(Advertisement.author.ilike(f"%{author}%"))
    if is_cash is not None:
        query = query.filter(Advertisement.is_cash == is_cash)
    if created_after:
        query = query.filter(Advertisement.created_at >= created_after)
    if created_before:
        query = query.filter(Advertisement.created_at <= created_before)
    return query.all()