from fastapi import APIRouter
from ..utils.email_utils import send_email

router = APIRouter(prefix="/contact", tags=["contact"])

@router.post('/')
def contact(name: str, email: str, message: str):
    send_email(email, "New contact request", f"Name: {name}\nMessage: {message}")
    return {"ok": True, "message": "Contact request received"}
