
import pytest

from app.ticket import (
    create_ticket,
    Ticket,
    TicketPriority,
    TicketStatus
)
from app.ticket_manager import TicketManager


# Create a fresh database for every test
@pytest.fixture
def manager(tmp_path):
    db_path = tmp_path / "test_tickets.db"
    return TicketManager(db_path=db_path)


# TICKET CREATION TESTS

def test_create_ticket():
    ticket = create_ticket(
        "Ali Khan",
        "ali@company.com",
        "VPN issue",
        "Cannot connect",
        TicketPriority.HIGH
    )

    assert isinstance(ticket, Ticket)
    assert ticket.employee_name == "Ali Khan"
    assert ticket.priority == TicketPriority.HIGH
    assert ticket.status == TicketStatus.OPEN
    assert ticket.ticket_id is not None


def test_invalid_employee_name():
    with pytest.raises(ValueError):
        create_ticket("", "ali@company.com", "VPN issue", "Cannot connect")


def test_invalid_employee_email():
    with pytest.raises(ValueError):
        create_ticket("Ali", "", "VPN issue", "Cannot connect")


def test_invalid_subject():
    with pytest.raises(ValueError):
        create_ticket("Ali", "ali@company.com", "", "Cannot connect")


def test_invalid_description():
    with pytest.raises(ValueError):
        create_ticket("Ali", "ali@company.com", "VPN issue", "")


def test_invalid_priority():
    with pytest.raises(ValueError):
        create_ticket(
            "Ali",
            "ali@company.com",
            "VPN issue",
            "Cannot connect",
            "urgent"
        )


# TICKET MANAGER TESTS

def test_create_new_ticket(manager):
    ticket = manager.create_new_ticket(
        "Ali", "ali@company.com", "VPN issue", "Cannot connect"
    )

    saved_ticket = manager.get_ticket_by_id(ticket.ticket_id)

    assert saved_ticket == ticket


def test_get_all_tickets(manager):
    manager.create_new_ticket(
        "Ali", "ali@company.com", "VPN issue", "Cannot connect"
    )

    manager.create_new_ticket(
        "Sara", "sara@company.com", "Email issue", "Email unavailable"
    )

    assert len(manager.get_all_tickets()) == 2


def test_get_ticket_by_id(manager):
    ticket = manager.create_new_ticket(
        "Ali", "ali@company.com", "VPN issue", "Cannot connect"
    )

    found_ticket = manager.get_ticket_by_id(ticket.ticket_id)

    assert found_ticket == ticket


def test_get_nonexistent_ticket(manager):
    with pytest.raises(ValueError):
        manager.get_ticket_by_id("invalid-id")


def test_resolve_ticket_by_id(manager):
    ticket = manager.create_new_ticket(
        "Ali", "ali@company.com", "VPN issue", "Cannot connect"
    )

    resolved_ticket = manager.resolve_ticket_by_id(ticket.ticket_id)

    assert resolved_ticket.status == TicketStatus.RESOLVED

    # Verify that the database was updated
    saved_ticket = manager.get_ticket_by_id(ticket.ticket_id)
    assert saved_ticket.status == TicketStatus.RESOLVED


def test_resolve_nonexistent_ticket(manager):
    with pytest.raises(ValueError):
        manager.resolve_ticket_by_id("invalid-id")


def test_resolve_ticket_twice(manager):
    ticket = manager.create_new_ticket(
        "Ali", "ali@company.com", "VPN issue", "Cannot connect"
    )

    manager.resolve_ticket_by_id(ticket.ticket_id)

    with pytest.raises(ValueError):
        manager.resolve_ticket_by_id(ticket.ticket_id)
        
def test_ticket_persistence(tmp_path):
    db_path = tmp_path / "persistence_test.db"

    # First manager: create ticket
    manager1 = TicketManager(db_path=db_path)

    ticket = manager1.create_new_ticket(
        "Ali Khan",
        "ali@company.com",
        "VPN issue",
        "Cannot connect",
        TicketPriority.HIGH
    )

    # Second manager: simulate a fresh application instance
    manager2 = TicketManager(db_path=db_path)

    saved_ticket = manager2.get_ticket_by_id(ticket.ticket_id)

    assert saved_ticket.ticket_id == ticket.ticket_id
    assert saved_ticket.subject == ticket.subject
    assert saved_ticket.status == TicketStatus.OPEN