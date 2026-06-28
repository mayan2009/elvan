from app.database import engine, SessionLocal, Base
from app import crud, schemas

SAMPLE_PRODUCTS = [
    {
        "title": "Elvan Wireless Headphones",
        "description": "Noise-cancelling Bluetooth headphones with long battery life.",
        "price": 99.99,
        "stock": 25,
    },
    {
        "title": "Elvan Smart Watch",
        "description": "Track your fitness, heart rate, and notifications.",
        "price": 149.99,
        "stock": 18,
    },
    {
        "title": "Elvan Home Speaker",
        "description": "High-fidelity smart speaker with voice assistant support.",
        "price": 79.99,
        "stock": 40,
    },
]

ADMIN_EMAIL = "admin@elvan.com"
ADMIN_PASSWORD = "admin123"


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        existing_admin = crud.get_user_by_email(db, ADMIN_EMAIL)
        if not existing_admin:
            print(f"Creating admin user {ADMIN_EMAIL}")
            admin_schema = schemas.UserCreate(email=ADMIN_EMAIL, password=ADMIN_PASSWORD)
            admin = crud.create_user(db, admin_schema)
            admin.is_admin = True
            admin.is_active = True
            db.add(admin)
            db.commit()
        else:
            print(f"Admin user {ADMIN_EMAIL} already exists")

        products = db.query(crud.models.Product).count()
        if products == 0:
            print("Seeding sample products")
            for product_data in SAMPLE_PRODUCTS:
                product_schema = schemas.ProductCreate(**product_data)
                crud.create_product(db, product_schema)
        else:
            print("Products already seeded")

        print("Seed complete")
    finally:
        db.close()


if __name__ == '__main__':
    seed()
