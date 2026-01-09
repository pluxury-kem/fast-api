from sqlalchemy.orm import Session
from sqlalchemy import select
from .models import Advertisement
from .schemas import AdvertisementCreate, AdvertisementUpdate


def create_ad(db: Session, data: AdvertisementCreate):
    ad = Advertisement(**data.model_dump())
    db.add(ad)
    db.commit()
    db.refresh(ad)
    return ad


def get_ad(db: Session, ad_id: int):
    return db.get(Advertisement, ad_id)


def delete_ad(db: Session, ad_id: int):
    ad = get_ad(db, ad_id)
    if ad:
        db.delete(ad)
        db.commit()
    return ad


def update_ad(db: Session, ad_id: int, data: AdvertisementUpdate):
    ad = get_ad(db, ad_id)
    if not ad:
        return None
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(ad, field, value)
        db.commit()
        db.refresh(ad)
    return ad


def search_ads(db: Session, **filters):
    query = select(Advertisement)
    for field, value in filters.items():
        query = query.where(getattr(Advertisement, field).ilike(f"%{value}%"))
    return db.scalars(query).all()