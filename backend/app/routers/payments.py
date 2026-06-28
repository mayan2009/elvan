from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/payments", tags=["payments"])

@router.post('/charge')
def charge_payment(amount: float, currency: str = 'usd'):
    if amount <= 0:
        raise HTTPException(status_code=400, detail='Invalid amount')
    return {"status": "success", "amount": amount, "currency": currency, "provider": "stripe-placeholder"}
