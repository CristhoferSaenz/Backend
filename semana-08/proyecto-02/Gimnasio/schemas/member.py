from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict, EmailStr, Field


class MemberCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    plan_name: str = Field(default="Mensual", min_length=2, max_length=80)
    active: bool = True


class MemberResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    email: str
    plan_name: str
    active: bool
    created_at: datetime