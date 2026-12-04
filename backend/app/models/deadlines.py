from sqlalchemy import Column, Integer, String, Boolean
from ..database import Base
from .base import TimestampMixin


class ConferenceDeadline(Base, TimestampMixin):
    __tablename__ = "conference_deadlines"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), nullable=False)
    category = Column(String(50), nullable=False)  # ml, security, hardware, industry
    rank = Column(String(40))
    deadline_date = Column(String(20))  # ISO date YYYY-MM-DD (used for sorting & countdown)
    deadline_display = Column(String(250), nullable=False)
    workshop_info = Column(String(250))
    conference_dates = Column(String(100))
    location = Column(String(120))
    website_url = Column(String(300), nullable=False)
    is_workshop_only = Column(Boolean, default=False)
    display_order = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
