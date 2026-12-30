
from dataclasses import dataclass
from uuid import uuid4
from enum import Enum


class TicketStatus(Enum):
    OPEN ="open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"

class TicketPriority(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

@dataclass
class Ticket:

    ticket_id: str
    employee_name: str
    employee_email: str
    subject: str
    description: str
    status: TicketStatus = TicketStatus.OPEN
    priority: TicketPriority = TicketPriority.MEDIUM
    def resolve_ticket(self)-> None:

        if self.status == TicketStatus.RESOLVED:
            raise ValueError("Ticket is already resolved")

        self.status = TicketStatus.RESOLVED

    def reopen_ticket(self)-> None:
        if self.status == TicketStatus.OPEN:
                raise ValueError("Ticket is already open")
        
        self.status = TicketStatus.OPEN 

def create_ticket(
    employee_name : str,
    employee_email: str | None,
    subject: str,
    description: str,
    priority: TicketPriority=TicketPriority.MEDIUM
)-> Ticket:

    # Step 1: Validate input
    if not isinstance(priority, TicketPriority):
        raise ValueError("Invalid priority for the ticket")

    if not employee_name.strip():
        raise ValueError("Employee name cannot be empty")

    if not employee_email.strip():
        raise ValueError("Employee email cannot be empty")

    if not subject.strip():
        raise ValueError("Ticket subject cannot be empty")

    if not description.strip():
        raise ValueError("Ticket description cannot be empty")
    

    # Step 2: Generate unique ticket ID

    ticket_id = str(uuid4())

    # Step 3: Create ticket object

    ticket = Ticket(
        ticket_id=ticket_id,
        employee_name=employee_name.strip(),
        employee_email=employee_email.strip(),
        subject=subject.strip(),
        description=description.strip(),
        priority=priority
    )

    # Step 4: Return ticket

    return ticket

 