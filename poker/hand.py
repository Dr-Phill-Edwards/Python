from .card import Card

class HandError(Exception):
    pass

class Hand:
    def __init__(hand: Hand, cards: str):
        hand.cardString = cards
        hand.cards = set()
        if len(hand.cards) != 5:
            raise HandError("Expected 5 unique cards")

    def __str__(hand: Hand) -> str:
        return hand.cardString

