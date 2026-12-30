
import pytest

from app.analysis import TicketAnalysis, TicketCategory
from app.ticket import TicketPriority


def test_valid_ticket_analysis():
    analysis = TicketAnalysis(
        category=TicketCategory.NETWORK,
        suggested_priority=TicketPriority.HIGH,
        summary="Employee cannot connect to VPN.",
        confidence=0.95,
        needs_human_review=False,
        rationale="VPN connectivity issue reported."
    )

    assert analysis.category == TicketCategory.NETWORK
    assert analysis.suggested_priority == TicketPriority.HIGH
    assert analysis.confidence == 0.95


def test_invalid_confidence():
    with pytest.raises(ValueError):
        TicketAnalysis(
            category=TicketCategory.NETWORK,
            suggested_priority=TicketPriority.HIGH,
            summary="VPN connection failure.",
            confidence=1.5,
            needs_human_review=False,
            rationale="VPN issue reported."
        )
