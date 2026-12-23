from random import choice

class CardDeck:
    def __init__(self) -> None:
        self.deck: dict[str, int] = {
            'A': 4, '2': 4, '3': 4, '4': 4, '5': 4, '6': 4, '7': 4,
            '8': 4, '9': 4, '10': 4, 'J': 4, 'Q': 4, 'K': 4
        }

class Entity:
    def __init__(self):
        self.hand: list[str] = []

class Player(Entity):
    pass

class Dealer(Entity):
    pass
