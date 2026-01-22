from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.core.rbac import require_seller
from app.modules.marketplace.schemas import OfferCreate, OfferResponse
from app.modules.marketplace.service import create_offer, list_offers
from app.modules.auth.models import User

router = APIRouter(prefix="/v1/offers", tags=["offers"])

@router.post("", response_model=OfferResponse)
def create(
    payload: OfferCreate,
    db: Session = Depends(get_db),
    seller: User = Depends(require_seller),
):
    return create_offer(db, payload, seller)

@router.get("", response_model=list[OfferResponse])
def list_all(db: Session = Depends(get_db)):
    return list_offers(db)
