from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from .. import models
from .auth import get_admin_user

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get('/stats')
def stats(db: Session = Depends(get_db), _admin = Depends(get_admin_user)):
    users = db.query(models.User).count()
    products = db.query(models.Product).count()
    orders = db.query(models.Order).count()
    return {"users": users, "products": products, "orders": orders}
