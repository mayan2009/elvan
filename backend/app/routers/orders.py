from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, crud, models
from ..database import get_db
from .auth import get_current_active_user

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post('/')
def create_order(payload: schemas.OrderCreate, current_user: models.User = Depends(get_current_active_user), db: Session = Depends(get_db)):
    # Calculate total from cart items
    items = crud.get_cart_items(db, current_user.id)
    if not items:
        raise HTTPException(status_code=400, detail='Cart is empty')
    total = 0
    for it in items:
        prod = crud.get_product(db, it.product_id)
        total += float(prod.price) * it.quantity
    order = crud.create_order_from_cart(db, current_user.id, total)
    # Clear cart items - simple implementation
    for it in items:
        crud.remove_cart_item(db, it.id)
    return order

@router.get('/{order_id}')
def get_order(order_id: int, current_user: models.User = Depends(get_current_active_user), db: Session = Depends(get_db)):
    order = db.query(models.Order).filter(models.Order.id==order_id, models.Order.user_id==current_user.id).first()
    if not order:
        raise HTTPException(status_code=404, detail='Order not found')
    return order

@router.post('/{order_id}/track')
def track_order(order_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_active_user)):
    order = db.query(models.Order).filter(models.Order.id==order_id, models.Order.user_id==current_user.id).first()
    if not order:
        raise HTTPException(status_code=404, detail='Order not found')
    return {"order_id": order.id, "status": order.status}
