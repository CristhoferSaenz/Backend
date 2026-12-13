from datetime import datetime, timezone
from typing import Optional
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Text, ForeignKey, DateTime
from db import db


class RoutineModel(db.Model):
    __tablename__ = "routines"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(150), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    difficulty: Mapped[str] = mapped_column(String(50), nullable=False, default="Intermedia")
    duration_minutes: Mapped[int] = mapped_column(Integer, nullable=False, default=45)
    image_url: Mapped[Optional[str]] = mapped_column(String(500), nullable=True)
    image_public_id: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=lambda: datetime.now(timezone.utc)
    )

    trainer_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("trainers.id"), nullable=False
    )
    member_id: Mapped[Optional[int]] = mapped_column(
        Integer, ForeignKey("members.id"), nullable=True
    )

    trainer: Mapped["TrainerModel"] = relationship(back_populates="routines")
    member: Mapped[Optional["MemberModel"]] = relationship(back_populates="routines")