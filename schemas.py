from pydantic import BaseModel


class InteractionBase(BaseModel):
    hcp_name: str
    hospital: str
    interaction_type: str
    notes: str
    summary: str
    next_action: str


class InteractionCreate(InteractionBase):
    pass


class InteractionResponse(InteractionBase):
    id: int

    class Config:
        from_attributes = True