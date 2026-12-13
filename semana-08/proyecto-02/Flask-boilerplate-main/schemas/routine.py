from datetime import datetime
from typing import Literal, Optional
from pydantic import BaseModel, ConfigDict, Field


class RoutineCreate(BaseModel):
    title: str = Field(min_length=2, max_length=150)
    description: Optional[str] = None
    difficulty: Literal["Principiante", "Intermedia", "Avanzada"] = "Intermedia"
    duration_minutes: int = Field(default=45, ge=5, le=300)
    trainer_id: int = Field(gt=0)
    member_id: Optional[int] = Field(default=None, gt=0)


class RoutineUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=2, max_length=150)
    description: Optional[str] = None
    difficulty: Optional[Literal["Principiante", "Intermedia", "Avanzada"]] = None
    duration_minutes: Optional[int] = Field(default=None, ge=5, le=300)
    trainer_id: Optional[int] = Field(default=None, gt=0)
    member_id: Optional[int] = Field(default=None, gt=0)


class RoutineResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: Optional[str]
    difficulty: str
    duration_minutes: int
    image_url: Optional[str]
    image_public_id: Optional[str]
    trainer_id: int
    member_id: Optional[int]
    created_at: datetime