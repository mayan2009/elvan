from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import engine, Base

from .routers import auth, products, cart, wishlist, orders, reviews, coupons, payments, contact, admin

app = FastAPI(title="Elvan API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    # create DB tables if they do not exist
    Base.metadata.create_all(bind=engine)


@app.get("/health")
def health_check():
    return {"status": "ok", "message": "Elvan backend is running"}


# include routers
app.include_router(auth)
app.include_router(products)
app.include_router(cart)
app.include_router(wishlist)
app.include_router(orders)
app.include_router(reviews)
app.include_router(coupons)
app.include_router(payments)
app.include_router(contact)
app.include_router(admin)
