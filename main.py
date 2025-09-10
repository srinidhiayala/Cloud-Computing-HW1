from __future__ import annotations

import os
import socket
from datetime import datetime

from typing import Dict, List
from uuid import UUID

from fastapi import FastAPI, HTTPException
from fastapi import Query, Path
from typing import Optional

from models.person import PersonCreate, PersonRead, PersonUpdate
from models.tennis_racket import TennisRacketCreate, TennisRacketRead, TennisRacketUpdate
from models.health import Health

port = int(os.environ.get("FASTAPIPORT", 8000))

# -----------------------------------------------------------------------------
# Fake in-memory "databases"
# -----------------------------------------------------------------------------
persons: Dict[UUID, PersonRead] = {}
tennis_rackets: Dict[UUID, TennisRacketRead] = {}

app = FastAPI(
    title="Tennis Player/Racket API",
    description="Demo FastAPI app using Pydantic v2 models for Tennis Players and Rackets",
    version="0.1.0",
)

# -----------------------------------------------------------------------------
# Tennis Racket endpoints
# -----------------------------------------------------------------------------

def make_health(echo: Optional[str], path_echo: Optional[str]=None) -> Health:
    return Health(
        status=200,
        status_message="OK",
        timestamp=datetime.utcnow().isoformat() + "Z",
        ip_address=socket.gethostbyname(socket.gethostname()),
        echo=echo,
        path_echo=path_echo
    )

@app.get("/health", response_model=Health)
def get_health_no_path(echo: str | None = Query(None, description="Optional echo string")):
    # Works because path_echo is optional in the model
    return make_health(echo=echo, path_echo=None)

@app.get("/health/{path_echo}", response_model=Health)
def get_health_with_path(
    path_echo: str = Path(..., description="Required echo in the URL path"),
    echo: str | None = Query(None, description="Optional echo string"),
):
    return make_health(echo=echo, path_echo=path_echo)

@app.post("/tennis-rackets", response_model=TennisRacketRead, status_code=201)
def create_tennis_racket(racket: TennisRacketCreate):
    if racket.id in tennis_rackets:
        raise HTTPException(status_code=400, detail="Tennis racket with this ID already exists")
    tennis_rackets[racket.id] = TennisRacketRead(**racket.model_dump())
    return tennis_rackets[racket.id]

@app.get("/tennis-rackets", response_model=List[TennisRacketRead])
def list_tennis_rackets(
    tension: Optional[str] = Query(None, description="Filter by string tension"),
    brand: Optional[str] = Query(None, description="Filter by brand"),
    model: Optional[str] = Query(None, description="Filter by model"),
    length: Optional[str] = Query(None, description="Filter by length"),
):
    results = list(tennis_rackets.values())

    if tension is not None:
        results = [r for r in results if r.tension == tension]
    if brand is not None:
        results = [r for r in results if r.brand == brand]
    if model is not None:
        results = [r for r in results if r.model == model]
    if length is not None:
        results = [r for r in results if r.length == length]

    return results

@app.get("/tennis-rackets/{racket_id}", response_model=TennisRacketRead)
def get_tennis_racket(racket_id: UUID):
    if racket_id not in tennis_rackets:
        raise HTTPException(status_code=404, detail="Tennis racket not found")
    return tennis_rackets[racket_id]

@app.patch("/tennis-rackets/{racket_id}", response_model=TennisRacketRead)
def update_tennis_racket(racket_id: UUID, update: TennisRacketUpdate):
    if racket_id not in tennis_rackets:
        raise HTTPException(status_code=404, detail="Tennis racket not found")
    stored = tennis_rackets[racket_id].model_dump()
    stored.update(update.model_dump(exclude_unset=True))
    tennis_rackets[racket_id] = TennisRacketRead(**stored)
    return tennis_rackets[racket_id]

# -----------------------------------------------------------------------------
# Tennis Player endpoints
# -----------------------------------------------------------------------------
@app.post("/tennis-players", response_model=PersonRead, status_code=201)
def create_tennis_player(player: PersonCreate):
    # Each player gets its own UUID; stored as PersonRead
    player_read = PersonRead(**player.model_dump())
    persons[player_read.id] = player_read
    return player_read

@app.get("/tennis-players", response_model=List[PersonRead])
def list_tennis_players(
    player_id: Optional[str] = Query(None, description="Filter by Tennis Player ID"),
    first_name: Optional[str] = Query(None, description="Filter by first name"),
    last_name: Optional[str] = Query(None, description="Filter by last name"),
    email: Optional[str] = Query(None, description="Filter by email"),
    phone: Optional[str] = Query(None, description="Filter by phone number"),
    birth_date: Optional[str] = Query(None, description="Filter by date of birth (YYYY-MM-DD)"),
    skill_level: Optional[str] = Query(None, description="Filter by skill level"),
):
    results = list(persons.values())

    if player_id is not None:
        results = [p for p in results if p.player_id == player_id]
    if first_name is not None:
        results = [p for p in results if p.first_name == first_name]
    if last_name is not None:
        results = [p for p in results if p.last_name == last_name]
    if email is not None:
        results = [p for p in results if p.email == email]
    if phone is not None:
        results = [p for p in results if p.phone == phone]
    if birth_date is not None:
        results = [p for p in results if str(p.birth_date) == birth_date]
    if skill_level is not None:
        results = [p for p in results if p.skill_level == skill_level]

    return results

@app.get("/tennis-players/{player_id}", response_model=PersonRead)
def get_tennis_player(player_id: UUID):
    if player_id not in persons:
        raise HTTPException(status_code=404, detail="Tennis player not found")
    return persons[player_id]

@app.patch("/tennis-players/{player_id}", response_model=PersonRead)
def update_tennis_player(player_id: UUID, update: PersonUpdate):
    if player_id not in persons:
        raise HTTPException(status_code=404, detail="Tennis player not found")
    stored = persons[player_id].model_dump()
    stored.update(update.model_dump(exclude_unset=True))
    persons[player_id] = PersonRead(**stored)
    return persons[player_id]

# -----------------------------------------------------------------------------
# Root
# -----------------------------------------------------------------------------
@app.get("/")
def root():
    return {"message": "Welcome to the Tennis Player/Racket API. See /docs for OpenAPI UI."}

# -----------------------------------------------------------------------------
# Entrypoint for `python main.py`
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
