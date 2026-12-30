
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict

from app.ticket import Ticket, TicketPriority, TicketStatus
from app.ticket_manager import TicketManager

from app.analysis import TicketAnalysis
from app.classifier import TicketClassifier


app = FastAPI(
    title="AI IT Service Desk API",
    description="Backend API for managing IT support tickets",
    version="1.0.0"
)

manager = TicketManager()

classifier = None

def get_classifier():
    global classifier

    if classifier is None:
        classifier = TicketClassifier()

    return classifier

class TicketCreateRequest(BaseModel):
    employee_name: str
    employee_email: str
    subject: str
    description: str
    priority: TicketPriority = TicketPriority.MEDIUM


class TicketResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    ticket_id: str
    employee_name: str
    employee_email: str
    subject: str
    description: str
    status: TicketStatus
    priority: TicketPriority


@app.get("/")
def home():
    return {"message": "AI IT Service Desk API is running"}


@app.post("/tickets", response_model=TicketResponse)
def create_new_ticket(request: TicketCreateRequest):

    ticket = manager.create_new_ticket(
        request.employee_name,
        request.employee_email,
        request.subject,
        request.description,
        request.priority
    )

    return ticket


@app.get("/tickets", response_model=list[TicketResponse])
def get_all_tickets():

    return manager.get_all_tickets()


@app.get("/tickets/{ticket_id}", response_model=TicketResponse)
def get_ticket(ticket_id: str):

    try:
        return manager.get_ticket_by_id(ticket_id)

    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )


@app.patch("/tickets/{ticket_id}/resolve", response_model=TicketResponse)
def resolve_ticket(ticket_id: str):

    try:
        ticket = manager.get_ticket_by_id(ticket_id)

        if ticket.status == TicketStatus.RESOLVED:
            raise HTTPException(
                status_code=409,
                detail="Ticket is already resolved"
            )

        return manager.resolve_ticket_by_id(ticket_id)

    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

@app.post(
    "/tickets/{ticket_id}/analyze",
    response_model=TicketAnalysis
)
def analyze_ticket(ticket_id: str):

    # Step 1: Retrieve ticket
    try:
        ticket = manager.get_ticket_by_id(ticket_id)
    except ValueError:
        raise HTTPException(
            status_code=404,
            detail="Ticket not found"
        )

    # Step 2: Analyse using Gemini
    try:
        analysis = get_classifier().analyze_ticket(
            subject=ticket.subject,
            description=ticket.description
        )
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="AI ticket analysis failed"
        )

    # Step 3: Save analysis in SQLite
    try:
        manager.save_ticket_analysis(
            ticket_id,
            analysis
        )
    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Failed to save ticket analysis"
        )

    # Step 4: Return validated analysis
    return analysis
