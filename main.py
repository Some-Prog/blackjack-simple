from random import choice

class CardDeck:
    types_of_cards: list[str] = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
    def __init__(self) -> None:
        self.deck: dict[str, int] = {
            'A': 4, '2': 4, '3': 4, '4': 4, '5': 4, '6': 4, '7': 4,
            '8': 4, '9': 4, '10': 4, 'J': 4, 'Q': 4, 'K': 4
        }

    def draw(self) -> str:
        while True:
            card_type: str = choice(self.types_of_cards)
            if self.deck[card_type] > 0:
                self.deck[card_type] -= 1
                return card_type



class Entity:
    def __init__(self):
        self.hand: list[str] = []

class Player(Entity):
    pass

class Dealer(Entity):
    pass
