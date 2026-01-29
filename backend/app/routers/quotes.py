import random
from fastapi import APIRouter

router = APIRouter(prefix="/quotes", tags=["quotes"])

POKER_QUOTES = [
    "If you can't spot the sucker in your first half hour at the table, then you are the sucker.",
    "Poker is a skill game pretending to be a chance game.",
    "The cardinal sin in poker is becoming emotionally involved.",
    "In poker, you don't play your cards. You play the people across from you.",
    "Trust everyone, but always cut the cards.",
    "Fold and live to fold again.",
    "Aces are larger than life and greater than mountains.",
    "It's not whether you won or lost, but how many bad beat stories you told.",
    "The next best thing to gambling and winning is gambling and losing.",
    "Poker takes a day to learn and a lifetime to master.",
]


@router.get("")
async def get_random_quote():
    return {"quote": random.choice(POKER_QUOTES)}
