from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, crud, models
from ..database import get_db
from .auth import get_current_active_user

router = APIRouter(prefix="/cart", tags=["cart"])

@router.get('/')
def view_cart(current_user: models.User = Depends(get_current_active_user), db: Session = Depends(get_db)):
    items = crud.get_cart_items(db, current_user.id)
    return items

@router.post('/add')
def add_item(item: schemas.CartItemCreate, current_user: models.User = Depends(get_current_active_user), db: Session = Depends(get_db)):
    p = crud.get_product(db, item.product_id)
    if not p:
        raise HTTPException(status_code=404, detail='Product not found')
    if p.stock < item.quantity:
        raise HTTPException(status_code=400, detail='Not enough stock')
    ci = crud.add_to_cart(db, current_user.id, item.product_id, item.quantity)
    return ci

@router.post('/remove')
def remove_item(item_id: int, current_user: models.User = Depends(get_current_active_user), db: Session = Depends(get_db)):
    ok = crud.remove_cart_item(db, item_id)
    if not ok:
        raise HTTPException(status_code=404, detail='Item not found')
    return {"ok": True}
