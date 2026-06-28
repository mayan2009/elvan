from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, crud, models
from ..database import get_db
from .auth import get_current_active_user

router = APIRouter(prefix="/reviews", tags=["reviews"])

@router.post('/{product_id}')
def add_review(product_id: int, payload: schemas.ReviewCreate, current_user: models.User = Depends(get_current_active_user), db: Session = Depends(get_db)):
    p = crud.get_product(db, product_id)
    if not p:
        raise HTTPException(status_code=404, detail='Product not found')
    r = crud.add_review(db, current_user.id, product_id, payload.rating, payload.comment)
    return r

@router.get('/{product_id}')
def list_reviews(product_id: int, db: Session = Depends(get_db)):
    return crud.list_reviews(db, product_id)
