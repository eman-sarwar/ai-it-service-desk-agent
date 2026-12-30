
import sqlite3
from pathlib import Path

from app.ticket import (
    create_ticket,
    Ticket,
    TicketPriority,
    TicketStatus
)


DATABASE_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "tickets.db"
)


class TicketManager:

    def __init__(self, db_path=DATABASE_PATH):
        self.db_path = str(db_path)

        Path(self.db_path).parent.mkdir(
            parents=True,
            exist_ok=True
        )

        self.initialize_database()

    def get_connection(self):
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def initialize_database(self):

        with self.get_connection() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS tickets (
                    ticket_id TEXT PRIMARY KEY,
                    employee_name TEXT NOT NULL,
                    employee_email TEXT NOT NULL,
                    subject TEXT NOT NULL,
                    description TEXT NOT NULL,
                    status TEXT NOT NULL,
                    priority TEXT NOT NULL
                )
            """)

    def row_to_ticket(self, row):

        return Ticket(
            ticket_id=row["ticket_id"],
            employee_name=row["employee_name"],
            employee_email=row["employee_email"],
            subject=row["subject"],
            description=row["description"],
            status=TicketStatus(row["status"]),
            priority=TicketPriority(row["priority"])
        )

    def create_new_ticket(
        self,
        employee_name: str,
        employee_email: str,
        subject: str,
        description: str,
        priority: TicketPriority = TicketPriority.MEDIUM
    ) -> Ticket:

        ticket = create_ticket(
            employee_name,
            employee_email,
            subject,
            description,
            priority
        )

        with self.get_connection() as connection:
            connection.execute("""
                INSERT INTO tickets (
                    ticket_id,
                    employee_name,
                    employee_email,
                    subject,
                    description,
                    status,
                    priority
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                ticket.ticket_id,
                ticket.employee_name,
                ticket.employee_email,
                ticket.subject,
                ticket.description,
                ticket.status.value,
                ticket.priority.value
            ))

        return ticket

    def get_all_tickets(self) -> list[Ticket]:

        with self.get_connection() as connection:
            rows = connection.execute(
                "SELECT * FROM tickets"
            ).fetchall()

        return [self.row_to_ticket(row) for row in rows]

    def get_ticket_by_id(self, ticket_id: str) -> Ticket:

        with self.get_connection() as connection:
            row = connection.execute(
                "SELECT * FROM tickets WHERE ticket_id = ?",
                (ticket_id,)
            ).fetchone()

        if row is None:
            raise ValueError("Ticket not found")

        return self.row_to_ticket(row)

    def resolve_ticket_by_id(self, ticket_id: str) -> Ticket:

        ticket = self.get_ticket_by_id(ticket_id)

        ticket.resolve_ticket()

        with self.get_connection() as connection:
            connection.execute(
                """
                UPDATE tickets
                SET status = ?
                WHERE ticket_id = ?
                """,
                (ticket.status.value, ticket_id)
            )

        return ticket
