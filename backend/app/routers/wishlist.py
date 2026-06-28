from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import crud, models
from ..database import get_db
from .auth import get_current_active_user

router = APIRouter(prefix="/wishlist", tags=["wishlist"])

@router.get('/')
def get_wishlist(current_user: models.User = Depends(get_current_active_user), db: Session = Depends(get_db)):
    return crud.get_wishlist(db, current_user.id)

@router.post('/add')
def add_wishlist(product_id: int, current_user: models.User = Depends(get_current_active_user), db: Session = Depends(get_db)):
    product = crud.get_product(db, product_id)
    if not product:
        raise HTTPException(status_code=404, detail='Product not found')
    return crud.add_to_wishlist(db, current_user.id, product_id)

@router.post('/remove')
def remove_wishlist(item_id: int, current_user: models.User = Depends(get_current_active_user), db: Session = Depends(get_db)):
    item = db.query(models.WishlistItem).filter(models.WishlistItem.id==item_id, models.WishlistItem.user_id==current_user.id).first()
    if not item:
        raise HTTPException(status_code=404, detail='Item not found')
    db.delete(item)
    db.commit()
    return {"ok": True}
