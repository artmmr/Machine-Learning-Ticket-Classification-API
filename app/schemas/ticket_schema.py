from pydantic import BaseModel, ConfigDict


class TicketResponse(BaseModel):
    id: int
    title: str
    description: str
    department_id: int
    category: str
    priority: str
    status: str

    model_config = ConfigDict(from_attributes=True)

