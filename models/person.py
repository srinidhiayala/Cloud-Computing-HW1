from __future__ import annotations

from typing import Optional, List, Annotated
from uuid import UUID, uuid4
from datetime import date, datetime
from pydantic import BaseModel, Field, EmailStr, StringConstraints

# Tennis Player ID: 2–3 lowercase letters + 1–4 digits (e.g., abc1234)
PlayerIDType = Annotated[str, StringConstraints(pattern=r"^[a-z]{2,3}\d{1,4}$")]


class PersonBase(BaseModel):
    player_id: PlayerIDType = Field(
        ...,
        description="Tennis Player ID (2–3 lowercase letters + 1–4 digits).",
        json_schema_extra={"example": "abc1234"},
    )
    first_name: str = Field(
        ...,
        description="Given name.",
        json_schema_extra={"example": "Roger"},
    )
    last_name: str = Field(
        ...,
        description="Family name.",
        json_schema_extra={"example": "Federer"},
    )
    email: EmailStr = Field(
        ...,
        description="Primary email address.",
        json_schema_extra={"example": "roger@tennis.com"},
    )
    phone: Optional[str] = Field(
        None,
        description="Contact phone number in any reasonable format.",
        json_schema_extra={"example": "+1-212-555-0199"},
    )
    birth_date: Optional[date] = Field(
        None,
        description="Date of birth (YYYY-MM-DD).",
        json_schema_extra={"example": "1981-08-08"},
    )
    skill_level: Optional[str] = Field(
        None,
        description="Tennis skill level (Beginner, Intermediate, Advanced, Professional).",
        json_schema_extra={"example": "Professional"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "player_id": "abc1234",
                    "first_name": "Roger",
                    "last_name": "Federer",
                    "email": "roger@tennis.com",
                    "phone": "+1-212-555-0199",
                    "birth_date": "1981-08-08",
                    "skill_level": "Professional",
                }
            ]
        }
    }


class PersonCreate(PersonBase):
    """Creation payload for a Person."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "player_id": "xy123",
                    "first_name": "Rafael",
                    "last_name": "Nadal",
                    "email": "rafael@tennis.com",
                    "phone": "+1-202-555-0101",
                    "birth_date": "1986-06-03",
                    "skill_level": "Professional",
                }
            ]
        }
    }


class PersonUpdate(BaseModel):
    """Partial update for a Person; supply only fields to change."""
    player_id: Optional[PlayerIDType] = Field(
        None, description="Tennis Player ID.", json_schema_extra={"example": "ab1234"}
    )
    first_name: Optional[str] = Field(None, json_schema_extra={"example": "Novak"})
    last_name: Optional[str] = Field(None, json_schema_extra={"example": "Djokovic"})
    email: Optional[EmailStr] = Field(None, json_schema_extra={"example": "novak@tennis.com"})
    phone: Optional[str] = Field(None, json_schema_extra={"example": "+44 20 7946 0958"})
    birth_date: Optional[date] = Field(None, json_schema_extra={"example": "1987-05-22"})
    skill_level: Optional[str] = Field(
        None, 
        description="Tennis skill level.", 
        json_schema_extra={"example": "Advanced"}
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {"first_name": "Novak", "last_name": "Djokovic"},
                {"phone": "+1-415-555-0199"},
                {"skill_level": "Advanced"},
            ]
        }
    }


class PersonRead(PersonBase):
    """Server representation returned to clients."""
    id: UUID = Field(
        default_factory=uuid4,
        description="Server-generated Person ID.",
        json_schema_extra={"example": "99999999-9999-4999-8999-999999999999"},
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Creation timestamp (UTC).",
        json_schema_extra={"example": "2025-01-15T10:20:30Z"},
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp (UTC).",
        json_schema_extra={"example": "2025-01-16T12:00:00Z"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "99999999-9999-4999-8999-999999999999",
                    "player_id": "abc1234",
                    "first_name": "Roger",
                    "last_name": "Federer",
                    "email": "roger@tennis.com",
                    "phone": "+1-212-555-0199",
                    "birth_date": "1981-08-08",
                    "skill_level": "Professional",
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }
