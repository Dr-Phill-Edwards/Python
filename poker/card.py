from enum import IntEnum

class CardError(Exception):
    pass

class Suit(IntEnum):
    Clubs = 1
    Diamonds = 2
    Hearts = 3
    Spades = 4

class Rank(IntEnum):
    Ace = 1
    Two = 2
    Three = 3
    Four = 4
    Five = 5
    Six = 6
    Seven = 7
    Eight = 8
    Nine = 9
    Ten = 10
    Jack = 11
    Queen = 12
    King = 13

class Card:
    def __init__(card, id: str):
        card.__ranks = 'A23456789JQK'
        card.__suits = 'CDHS'
        if len(id) != 2 or id[0] not in card.__ranks or id[1] not in card.__suits:
            raise CardError(f"invalid card {id}")
        card.id = id
        card.rank = Rank(card.__ranks.index(id[0]) + 1)
        card.suit = Suit(card.__suits.index(id[1]) + 1)

    def __str__(card) -> str:
        return f'{card.rank.name} of {card.suit.name}'

    def __hash__(card):
        return hash(card.id)

    def __eq__(card, other):
        return isinstance(other, Card) and card.id == other.id