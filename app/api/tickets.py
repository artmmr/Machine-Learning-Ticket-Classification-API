from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models import Department, Ticket
from app.schemas.ticket_schema import TicketResponse


router = APIRouter(
    prefix="/tickets",
    tags=["tickets"],
)


@router.get("/", response_model=list[TicketResponse])
def get_tickets(db: Session = Depends(get_db)):
    """Return all tickets."""
    tickets = db.query(Ticket).order_by(Ticket.id).all()
    return tickets


@router.get("/high-priority", response_model=list[TicketResponse])
def get_high_priority_tickets(db: Session = Depends(get_db)):
    """Return high-priority tickets."""
    tickets = (
        db.query(Ticket)
        .filter(Ticket.priority == "high")
        .order_by(Ticket.id)
        .all()
    )

    return tickets


@router.get("/analytics/by-category")
def get_ticket_count_by_category(db: Session = Depends(get_db)):
    """Return number of tickets per category."""
    results = (
        db.query(Ticket.category, func.count(Ticket.id).label("ticket_count"))
        .group_by(Ticket.category)
        .order_by(func.count(Ticket.id).desc())
        .all()
    )

    return [
        {"category": category, "ticket_count": ticket_count}
        for category, ticket_count in results
    ]


@router.get("/with-departments")
def get_tickets_with_departments(db: Session = Depends(get_db)):
    """Return tickets together with department names."""
    results = (
        db.query(
            Ticket.id,
            Ticket.title,
            Ticket.priority,
            Ticket.status,
            Department.name.label("department"),
        )
        .join(Department, Ticket.department_id == Department.id)
        .order_by(Ticket.id)
        .all()
    )

    return [
        {
            "id": ticket_id,
            "title": title,
            "priority": priority,
            "status": status,
            "department": department,
        }
        for ticket_id, title, priority, status, department in results
    ]


@router.get("/{ticket_id}", response_model=TicketResponse)
def get_ticket_by_id(ticket_id: int, db: Session = Depends(get_db)):
    """Return one ticket by ID."""
    ticket = db.query(Ticket).filter(Ticket.id == ticket_id).first()

    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return ticket
