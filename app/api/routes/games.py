from fastapi import APIRouter, HTTPException, Query
from typing import Annotated
from app.schemas.game import GameCreate, GameRead

router = APIRouter(prefix="/games", tags=["games"])

_DB: list[dict]= []
_SEQ = 1

@router.post("", response_model=GameRead, status_code=201)
def create_game(payload: GameCreate):
  global _SEQ
  record = {
    "id": _SEQ,
    "title": payload.title,
    "year": payload.year,
    "category": payload.category
  }
  _DB.append(record)
  _SEQ += 1
  return record

@router.get("", response_model=list[GameRead])
def list_games(q: Annotated[str | None, Query(description="Filtro por título")] = None):
  if not q:
    return _DB
  ql = q.lower()
  return [g for g in _DB if ql in g["title"].lower()]

@router.get("/{games_id}", response_model=GameRead)
def get_game(games_id: int):
  for g in _DB:
    if g["id"] == games_id:
      return g
  raise HTTPException(404, "Game nor found")

@router.delete("/{game_id}", status_code=204)
def delete_game(game_id: int):
  idx = next((i for i, g in enumerate(_DB) if g["id"] == game_id), None)
  if idx is None:
    raise HTTPException(404, "Game not found")
  _DB.pop(idx)
  return
