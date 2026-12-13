from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class TrainerCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    specialty: str = Field(min_length=2, max_length=120)
    email: EmailStr


class TrainerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    specialty: str
    email: str
    created_at: datetime