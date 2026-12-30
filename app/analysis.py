
from enum import Enum

from pydantic import BaseModel, Field

from app.ticket import TicketPriority


class TicketCategory(str, Enum):
    HARDWARE = "hardware"
    SOFTWARE = "software"
    NETWORK = "network"
    ACCOUNT_ACCESS = "account_access"
    EMAIL = "email"
    OTHER = "other"


class TicketAnalysis(BaseModel):
    category: TicketCategory

    suggested_priority: TicketPriority

    summary: str = Field(min_length=5)

    confidence: float = Field(ge=0, le=1)

    needs_human_review: bool

    rationale: str = Field(min_length=5)
