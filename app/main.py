from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional

from .database import SessionLocal, engine, Base
from .schemas import (
    AdvertisementCreate,
    AdvertisementUpdate,
    AdvertisementOut
)
from . import crud

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Advertisement Service")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/advertisement", response_model=AdvertisementOut)
def create_advertisement(data: AdvertisementCreate, db: Session = Depends(get_db)):
    return crud.create_ad(db, data)




@app.get("/advertisement/{advertisement_id}", response_model=AdvertisementOut)
def get_advertisement(advertisement_id: int, db: Session = Depends(get_db)):
    ad = crud.get_ad(db, advertisement_id)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return ad


@app.patch("/advertisement/{advertisement_id}", response_model=AdvertisementOut)
def update_advertisement(
    advertisement_id: int,
    data: AdvertisementUpdate,
    db: Session = Depends(get_db),
):
    ad = crud.update_ad(db, advertisement_id, data)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return ad


@app.delete("/advertisement/{advertisement_id}")
def delete_advertisement(advertisement_id: int, db: Session = Depends(get_db)):
    ad = crud.delete_ad(db, advertisement_id)
    if not ad:
        raise HTTPException(status_code=404, detail="Advertisement not found")
    return {"status": "deleted"}


@app.get("/advertisement", response_model=list[AdvertisementOut])
def search_advertisements(
    title: Optional[str] = Query(None),
    description: Optional[str] = Query(None),
    author: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    filters = {k: v for k, v in locals().items() if v and k != "db"}
    return crud.search_ads(db, **filters)