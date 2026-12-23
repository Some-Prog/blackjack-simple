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
        self.has_bust: bool = False

    def draw_card(self, drawn_card: str) -> None:
        self.hand.append(drawn_card)

    def update(self, new_card: str) -> None:
        self.draw_card(new_card)
        self.add_value(new_card)
        self.update_total()
        self.check_bust()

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

    def check_bust(self) -> None:
        if self.hand_value > 21:
            self.has_bust = True


class GameManager:
    def __init__(self, blackjack_value: int, dealer_minimum: int) -> None:
        self.card_deck: CardDeck = CardDeck()
        self.player: Entity = Entity()
        self.dealer: Entity = Entity()
        self.blackjack_value: int = blackjack_value
        self.dealer_minimum: int = dealer_minimum

    def display_before(self) -> None:
        print('Dealer:', end='')
        print(f' {self.dealer.hand[0]} *')
        print(f'(Hand Value: {self.dealer.hand[0]}?)')

        print('Player:', end='')
        for card in self.player.hand:
            print(f' {card}', end='')
        print()
        print(f'(Hand Value: {self.player.hand_value})')

    def display_after(self) -> None:
            print(f'Dealer:', end='')
            for card in self.dealer.hand:
                print(f' {card}', end='')
            print()
            print(f'(Hand Value: {self.dealer.hand_value})')
    
            print(f'Player:', end='')
            for card in self.player.hand:
                print(f' {card}', end='')
            print()
            print(f'(Hand Value: {self.player.hand_value})')

    def initiilize_game(self) -> None:
        for _ in range(2):
            drawn_card: str = self.card_deck.picked_up()
            self.player.update(drawn_card)

        for _ in range(2):
                drawn_card: str = self.card_deck.picked_up()
                self.dealer.update(drawn_card)

    def take_player_turn(self) -> str:
        while True:
            player_choice: str = input("Would you like to Hit?/ (y/n):")
            if not player_choice in ['y', 'n']:
                print('That is not a valid input...')
                continue

            break

        if player_choice == 'y':
            self.player.update(self.card_deck.picked_up())

        return player_choice

    def take_dealer_turn(self) -> None:
        while self.dealer.hand_value <= self.dealer_minimum:
            self.display_after()
            input('The dealer will draw. (Press anthing to continue.)')
            self.dealer.update(self.card_deck.picked_up())

    def check_player_bust(self) -> bool:
        return self.player.has_bust

    def determine_winner(self) -> None:
        if self.player.hand_value == 21:
            print('You win!')
        elif self.player.hand_value > self.dealer.hand_value:
            print('You beat the dealer! You win!')
        elif self.dealer.has_bust:
            print('The dealer had busted! You win!')
        elif self.player.hand_value == self.dealer.hand_value:
            print('Draw...')
        else:
            print('You lose...')


def main() -> None:
    blackjack_value: int = 21
    dealer_minimum: int = 16

    gm: GameManager = GameManager(blackjack_value, dealer_minimum)

    gm.initiilize_game()

    while gm.player.hand_value < blackjack_value:
        gm.display_before()
        player_choice: str = gm.take_player_turn()

        if player_choice == 'n':
            break


    if gm.check_player_bust():
        gm.display_before()
        print('You busted! You lose..')
        return

    gm.take_dealer_turn()
    gm.display_after()
    gm.determine_winner()

if __name__ == '__main__':
    main()