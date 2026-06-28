from sqlalchemy.orm import Session
from . import models, schemas
from jose import jwt
from datetime import datetime
from typing import List
import bcrypt


def get_password_hash(password: str) -> str:
    password_bytes = password.encode('utf-8')
    salt = bcrypt.gensalt()
    return bcrypt.hashpw(password_bytes, salt).decode('utf-8')


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

# Users
def create_user(db: Session, user: schemas.UserCreate):
    hashed = get_password_hash(user.password)
    db_user = models.User(email=user.email, hashed_password=hashed)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

# Products
def create_product(db: Session, product: schemas.ProductCreate):
    db_p = models.Product(
        title=product.title,
        description=product.description,
        price=product.price,
        stock=product.stock,
    )
    db.add(db_p)
    db.commit()
    db.refresh(db_p)
    return db_p

def get_product(db: Session, product_id: int):
    return db.query(models.Product).filter(models.Product.id == product_id).first()

def list_products(db: Session, skip: int = 0, limit: int = 100) -> List[models.Product]:
    return db.query(models.Product).offset(skip).limit(limit).all()

def update_product(db: Session, product_id: int, data: dict):
    db_p = get_product(db, product_id)
    if not db_p:
        return None
    for k, v in data.items():
        setattr(db_p, k, v)
    db.add(db_p)
    db.commit()
    db.refresh(db_p)
    return db_p

def delete_product(db: Session, product_id: int):
    db_p = get_product(db, product_id)
    if not db_p:
        return False
    db.delete(db_p)
    db.commit()
    return True

# Cart
def add_to_cart(db: Session, user_id: int, product_id: int, quantity: int = 1):
    item = db.query(models.CartItem).filter(models.CartItem.user_id==user_id, models.CartItem.product_id==product_id).first()
    if item:
        item.quantity += quantity
    else:
        item = models.CartItem(user_id=user_id, product_id=product_id, quantity=quantity)
        db.add(item)
    db.commit()
    return item

def get_cart_items(db: Session, user_id: int):
    return db.query(models.CartItem).filter(models.CartItem.user_id==user_id).all()

def remove_cart_item(db: Session, item_id: int):
    item = db.query(models.CartItem).filter(models.CartItem.id==item_id).first()
    if not item:
        return False
    db.delete(item)
    db.commit()
    return True

# Wishlist
def add_to_wishlist(db: Session, user_id: int, product_id: int):
    item = db.query(models.WishlistItem).filter(models.WishlistItem.user_id==user_id, models.WishlistItem.product_id==product_id).first()
    if item:
        return item
    item = models.WishlistItem(user_id=user_id, product_id=product_id)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item

def get_wishlist(db: Session, user_id: int):
    return db.query(models.WishlistItem).filter(models.WishlistItem.user_id==user_id).all()

# Orders (simple)
def get_cart_total(db: Session, user_id: int) -> float:
    items = db.query(models.CartItem).filter(models.CartItem.user_id == user_id).all()
    total = 0.0
    for item in items:
        product = get_product(db, item.product_id)
        if product:
            total += float(product.price) * item.quantity
    return total

def clear_cart_items(db: Session, user_id: int):
    db.query(models.CartItem).filter(models.CartItem.user_id == user_id).delete()
    db.commit()

def create_order_from_cart(db: Session, user_id: int, coupon_code: str | None = None):
    items = db.query(models.CartItem).filter(models.CartItem.user_id == user_id).all()
    if not items:
        return None
    total = 0.0
    for item in items:
        product = get_product(db, item.product_id)
        if not product or product.stock < item.quantity:
            return None
        total += float(product.price) * item.quantity
    if coupon_code:
        discount = 0.0
        if coupon_code.upper() == 'WELCOME10':
            discount = 0.10
        elif coupon_code.upper() == 'SUMMER20':
            discount = 0.20
        total = round(total * (1 - discount), 2)
    order = models.Order(user_id=user_id, total=total, status='pending')
    db.add(order)
    db.commit()
    db.refresh(order)
    for item in items:
        product = get_product(db, item.product_id)
        product.stock = max(0, product.stock - item.quantity)
        order_item = models.OrderItem(
            order_id=order.id,
            product_id=item.product_id,
            quantity=item.quantity,
            price=product.price,
        )
        db.add(order_item)
    clear_cart_items(db, user_id)
    db.commit()
    db.refresh(order)
    return order

def set_order_status(db: Session, order_id: int, status: str):
    order = db.query(models.Order).filter(models.Order.id==order_id).first()
    if not order:
        return None
    order.status = status
    db.add(order)
    db.commit()
    db.refresh(order)
    return order

# Reviews
def add_review(db: Session, user_id: int, product_id: int, rating: int, comment: str = None):
    r = models.Review(user_id=user_id, product_id=product_id, rating=rating, comment=comment)
    db.add(r)
    db.commit()
    db.refresh(r)
    return r

def list_reviews(db: Session, product_id: int):
    return db.query(models.Review).filter(models.Review.product_id==product_id).all()
