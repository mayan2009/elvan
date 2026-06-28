from fastapi import APIRouter

router = APIRouter(prefix="/coupons", tags=["coupons"])

# Simple coupon stub
COUPONS = {
    "WELCOME10": 0.10,
    "SUMMER20": 0.20,
}

@router.get('/{code}')
def validate_coupon(code: str):
    return {"code": code, "discount": COUPONS.get(code.upper(), 0.0)}
