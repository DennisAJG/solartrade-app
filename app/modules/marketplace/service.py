from sqlalchemy.orm import Session
from app.modules.marketplace.models import Offer
from app.modules.marketplace.schemas import OfferCreate
from app.modules.auth.models import User

def create_offer(
    db: Session,
    payload: OfferCreate,
    seller: User
):
    offer = Offer(
        seller_id=seller.id,
        region=payload.region,
        energy_type=payload.energy_type,
        price_kwh=payload.price_kwh,
    )
    db.add(offer)
    db.commit()
    db.refresh(offer)
    return offer

def list_offers(db: Session):
    return db.query(Offer).filter(Offer.status == "active").all()
