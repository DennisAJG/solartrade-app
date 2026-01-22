from pydantic import BaseModel, ConfigDict
from uuid import UUID
from decimal import Decimal

class OfferCreate(BaseModel):
    region: str
    energy_type: str
    price_kwh: Decimal

class OfferResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    seller_id: UUID
    region: str
    energy_type: str
    price_kwh: Decimal
    status: str
