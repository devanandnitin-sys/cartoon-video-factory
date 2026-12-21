from datetime import datetime
from pydantic import BaseModel, Field

class JobCreate(BaseModel):
    title: str = Field(default="Untitled cartoon", max_length=200)
    concept: str = Field(min_length=5, max_length=4000)

class JobRead(BaseModel):
    id: int
    title: str
    concept: str
    status: str
    script: str
    provider: str
    estimated_cost_inr: int
    error: str
    created_at: datetime
    updated_at: datetime
    model_config = {"from_attributes": True}
