from app.ticket import *
from app.ticket_manager import *


'''ticket1 = create_ticket(
    "Ali Khan",
    "ali@company.com",
    "Email not working",
    "Unable to access company email"
)

ticket2 = create_ticket(
    "Sara Ahmed",
    "sara@company.com",
    "Network outage",
    "Entire department has lost network access",
    TicketPriority.CRITICAL
)

print(ticket1.priority.value)
print(ticket2.priority.value)'''

manager= TicketManager()

ticket1= manager.create_new_ticket(  
    "Ali Khan",
    "ali@company.com",
    "VPN connection issue",
    "Cannot connect to company VPN",
    TicketPriority.HIGH
    )
ticket2 = manager.create_new_ticket(
    "Sara Ahmed",
    "sara@company.com",
    "Email not working",
    "Unable to access company email"
)
print("ALL TICKETS")

for ticket in manager.get_all_tickets():
    print(ticket.ticket_id)
    print(ticket.subject)
    print(ticket.priority.value)
    print("----------------")

print("SEARCHING FOR TICKET")

found_ticket = manager.get_ticket_by_id(ticket1.ticket_id)

print(found_ticket.subject)

print("Before resolution:", ticket1.status.value)

resolved_ticket = manager.resolve_ticket_by_id(ticket1.ticket_id)

print("After resolution:", resolved_ticket.status.value)