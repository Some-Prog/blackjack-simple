from random import choice


class CardDeck:
    types_of_cards: list[str] = ['A', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K']
    def __init__(self) -> None:
        self.deck: dict[str, int] = {
            'A': 4, '2': 4, '3': 4, '4': 4, '5': 4, '6': 4, '7': 4,
            '8': 4, '9': 4, '10': 4, 'J': 4, 'Q': 4, 'K': 4
        }

    def picked_up(self) -> str:
        while True:
            card_type: str = choice(self.types_of_cards)
            if self.deck[card_type] > 0:
                self.deck[card_type] -= 1
                return card_type



class Entity:
    def __init__(self):
        self.hand: list[str] = []
        self.hand_value: int = 0
        self.ace_ele_count: int = 0
        self.has_burst: bool = False

    def draw_card(self, drawn_card: str) -> None:
        self.hand.append(drawn_card)

    def update(self, new_card: str) -> None:
        self.draw_card(new_card)
        self.add_value(new_card)
        self.update_total()
        self.check_burst()

    def add_value(self, new_card: str) -> None:
        if new_card.isdigit():
            self.hand_value += int(new_card)
        elif new_card in ['J', 'Q', 'K']:
            self.hand_value += 10
        else:
            self.hand_value += 11
            self.ace_ele_count += 1

    def update_total(self) -> None:
        while self.ace_ele_count > 0:
            if self.hand_value > 21:
                self.hand_value -= 10
                self.ace_ele_count -= 1

            else:
                return

    def check_burst(self) -> None:
        if self.hand_value > 21:
            self.has_burst = True

class GameManager:
    def __init__(self):
        pass

    def display(self, player: Entity, dealer: Entity) -> None:
        print(f'Dealer:', end='')
        for card in dealer.hand:
            print(f' {card}', end='')
        print()

        print(f'Player:', end='')
        for card in player.hand:
            print(f' {card}', end='')
        print()

    def initiilize_game(self, player: Entity, dealer: Entity, deck: CardDeck) -> None:
        for _ in range(2):
            drawn_card: str = deck.picked_up()
            player.update(drawn_card)

        for _ in range(2):
                drawn_card: str = deck.picked_up()
                dealer.update(drawn_card)


class Player(Entity):
    pass

class Dealer(Entity):
    pass

def main() -> None:
    blackjack: int = 21

    card_deck: CardDeck = CardDeck()
    player: Player = Player()
    dealer: Dealer = Dealer()
    gm: GameManager = GameManager()

    gm.initiilize_game(player, dealer, card_deck)
    gm.display(player, dealer)


if __name__ == '__main__':
    main()