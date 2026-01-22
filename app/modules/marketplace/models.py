import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Numeric, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from app.core.db import Base

class Offer(Base):
    __tablename__ = "offers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    seller_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)

    region = Column(String, nullable=False)
    energy_type = Column(String, nullable=False)
    price_kwh = Column(Numeric(10, 4), nullable=False)

    status = Column(String, default="active")  # active | paused | expired
    created_at = Column(DateTime, default=datetime.utcnow)
