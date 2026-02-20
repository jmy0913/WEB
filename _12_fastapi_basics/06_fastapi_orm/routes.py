from typing import Annotated

from fastapi import APIRouter, HTTPException, Query
from sqlmodel import select

from database import SessionDep
from models import Hero, Gender

router = APIRouter()


@router.post("/heroes/")
def create_hero(hero: Hero, session: SessionDep) -> Hero:
    session.add(hero)
    session.commit()
    session.refresh(hero)
    return hero


@router.get("/heroes/")
def read_heroes(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
) -> list[Hero]:
    heroes = session.exec(select(Hero).offset(offset).limit(limit)).all()
    return heroes


@router.get("/heroes/gender/{gender}")
def read_heroes_by_gender(
    gender: Gender,
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
) -> list[Hero]:
    """Get heroes filtered by gender"""
    heroes = session.exec(
        select(Hero)
        .where(Hero.gender == gender) 
        .offset(offset)
        .limit(limit)
    ).all()
    return heroes


@router.get("/heroes/{hero_id}")
def read_hero(hero_id: int, session: SessionDep) -> Hero:
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    return hero


@router.put("/heroes/{hero_id}")
def update_hero(hero_id: int, hero_update: Hero, session: SessionDep) -> Hero:
    """Update a hero completely (PUT)"""
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    
    # Update all fields
    hero.name = hero_update.name
    hero.age = hero_update.age
    hero.secret_name = hero_update.secret_name
    hero.gender = hero_update.gender
    
    session.add(hero)
    session.commit()
    session.refresh(hero)
    return hero


@router.patch("/heroes/{hero_id}")
def patch_hero(hero_id: int, hero_patch: dict, session: SessionDep) -> Hero:
    """Partially update a hero (PATCH)"""
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    
    # Update only provided fields
    for field, value in hero_patch.items():
        if hasattr(hero, field):
            setattr(hero, field, value)
    
    session.add(hero)
    session.commit()
    session.refresh(hero)
    return hero


@router.delete("/heroes/{hero_id}")
def delete_hero(hero_id: int, session: SessionDep):
    hero = session.get(Hero, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    session.delete(hero)
    session.commit()
    return {"ok": True}
