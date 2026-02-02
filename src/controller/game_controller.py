from typing import Any, Callable

from src.common import MessageCode, IController, IObserver
from src.model import (
    GameStatus,
    GamePieces,
    GameTime,
    Player,
    Turn,
    EncounterContext
)
from src.view import ConsoleView


class GameController(IController, IObserver):

    def __init__(self):
        self.ui = ConsoleView()
        self.game_time = GameTime()
        self.player = Player()
        self.game_status = GameStatus(
            self.player,
            self.game_time
        )
        self.game_pieces = GamePieces(
            self.game_time
        )
        self.encounter_context = EncounterContext(
            self.player,
            self.game_pieces
        )
        self.the_turn = Turn.create(
            self.game_pieces,
            self.player,
            self,
            self.game_time,
            self.encounter_context
        )
        self.callbacks = []

        # Attach subjects
        self.player.attach(self)
        self.game_status.attach(self)

    def update(self):
        self._display_messages()
        self._update_full_state()

    def begin_game(self):
        self.game_status.post_message(MessageCode.WELCOME)
        self.run_game()

    def run_game(self):
        self.the_turn.start_turn()

        while not self.game_status.is_game_over:
            self._process_callbacks()

            if not self.the_turn.is_waiting_for_callback():
                # Call continue turn if it's not waiting
                # May be able to remove check because
                # all callbacks *should* be process before this call
                self.the_turn.continue_turn()

        self.the_turn.end_turn()
        self.game_status.reset()

    def get_input_with_callback(
            self,
            prompt: str,
            options: Any,
            callback: Callable[[Any], None]
    ) -> None:
        """
        Decrepit: use register_callback,
        this is an adapter for backward compatibility,
        """
        self.register_callback(prompt, options, callback)

    def register_callback(
            self,
            prompt,
            options,
            callback: Callable[[Any], None]
            ) -> None:
        """Register a callback to be executed later."""
        self.callbacks.append((prompt, options, callback))

    def _process_callbacks(self):
        """Uses the view to get input from the user for each callback."""
        for prompt, options, callback in self.callbacks:
            callback(self.ui.get_input(prompt, options))
        self.callbacks = []

    def _display_messages(self):
        """Helper to get messages from GameStatus and display them."""
        messages = self.game_status.get_messages()
        if messages:
            for msg in messages:
                self.ui.display_message(msg)
            self.game_status.clear_messages()

    def _update_full_state(self):
        """""Update the game display with current state"""""
        self.ui.display_player_state(
            player_health=self.player.get_health(),
            player_attack=self.player.get_attack_power(),
            items=[str(item.name) for item in self.player.get_inventory()]
        )

        self.ui.display_board(self.game_pieces.get_all_tiles())
