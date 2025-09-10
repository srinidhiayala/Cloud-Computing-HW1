from __future__ import annotations

from typing import Optional
from uuid import UUID, uuid4
from datetime import datetime
from pydantic import BaseModel, Field


class TennisRacketBase(BaseModel):
    id: UUID = Field(
        default_factory=uuid4,
        description="Persistent Tennis Racket ID (server-generated).",
        json_schema_extra={"example": "550e8400-e29b-41d4-a716-446655440000"},
    )
    tension: str = Field(
        ...,
        description="String tension (e.g., '50 lbs', '23 kg').",
        json_schema_extra={"example": "50 lbs"},
    )
    brand: str = Field(
        ...,
        description="Brand name of the tennis racket.",
        json_schema_extra={"example": "Wilson"},
    )
    model: str = Field(
        ...,
        description="Model name of the tennis racket.",
        json_schema_extra={"example": "Pro Staff"},
    )
    length: str = Field(
        ...,
        description="Length of the tennis racket (e.g., '27 inches', '68.5 cm').",
        json_schema_extra={"example": "27 inches"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "tension": "50 lbs",
                    "brand": "Wilson",
                    "model": "Pro Staff",
                    "length": "27 inches",
                }
            ]
        }
    }


class TennisRacketCreate(TennisRacketBase):
    """Creation payload; ID is generated server-side but present in the base model."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "11111111-1111-4111-8111-111111111111",
                    "tension": "55 lbs",
                    "brand": "Babolat",
                    "model": "Pure Drive",
                    "length": "27 inches",
                }
            ]
        }
    }


class TennisRacketUpdate(BaseModel):
    """Partial update; racket ID is taken from the path, not the body."""
    tension: Optional[str] = Field(
        None, description="String tension.", json_schema_extra={"example": "52 lbs"}
    )
    brand: Optional[str] = Field(
        None, description="Brand name.", json_schema_extra={"example": "Head"}
    )
    model: Optional[str] = Field(
        None, description="Model name.", json_schema_extra={"example": "Speed Pro"}
    )
    length: Optional[str] = Field(
        None, description="Length of the racket.", json_schema_extra={"example": "27.5 inches"}
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "tension": "52 lbs",
                    "brand": "Head",
                    "model": "Speed Pro",
                    "length": "27.5 inches",
                },
                {"tension": "48 lbs"},
            ]
        }
    }


class TennisRacketRead(TennisRacketBase):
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
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "tension": "50 lbs",
                    "brand": "Wilson",
                    "model": "Pro Staff",
                    "length": "27 inches",
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }
