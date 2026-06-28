from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import schemas, crud, models
from ..database import get_db
from .auth import get_admin_user, get_current_active_user

router = APIRouter(prefix="/products", tags=["products"])

@router.post('/', response_model=schemas.ProductOut)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db), _admin = Depends(get_admin_user)):
    return crud.create_product(db, product)

@router.get('/', response_model=list[schemas.ProductOut])
def list_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.list_products(db, skip=skip, limit=limit)

@router.get('/{product_id}', response_model=schemas.ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    p = crud.get_product(db, product_id)
    if not p:
        raise HTTPException(status_code=404, detail='Product not found')
    return p

@router.put('/{product_id}', response_model=schemas.ProductOut)
def update_product(product_id: int, payload: schemas.ProductCreate, db: Session = Depends(get_db), _admin = Depends(get_admin_user)):
    data = payload.dict()
    p = crud.update_product(db, product_id, data)
    if not p:
        raise HTTPException(status_code=404, detail='Product not found')
    return p

@router.delete('/{product_id}')
def delete_product(product_id: int, db: Session = Depends(get_db), _admin = Depends(get_admin_user)):
    ok = crud.delete_product(db, product_id)
    if not ok:
        raise HTTPException(status_code=404, detail='Product not found')
    return {"ok": True}

@router.post('/{product_id}/stock')
def update_stock(product_id: int, amount: int, db: Session = Depends(get_db), _admin = Depends(get_admin_user)):
    p = crud.get_product(db, product_id)
    if not p:
        raise HTTPException(status_code=404, detail='Product not found')
    p.stock = amount
    db.add(p)
    db.commit()
    db.refresh(p)
    return p
