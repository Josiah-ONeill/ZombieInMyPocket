"""some tests made with help form AI"""

import unittest
from unittest.mock import patch, Mock

from src import GameController
from src.common.enums import GameOverConditions, MessageCode


class TestController(unittest.TestCase):
    """tests for Turn (context and states"""

    def setUp(self):
        pass

    def test_initialization_sets_required_state(self):
        controller = GameController()

        self.assertIsNotNone(controller.game_pieces)
        self.assertIsNotNone(controller.the_turn)
        self.assertIsNotNone(controller.player)

    @patch('src.controller.game_controller.ConsoleView')
    def test_display_messages_success(self, mock_console):
        """
        Given there are messages in the game status
        When the messages are processed
        Then they are displayed on the UI and cleared from the status
        """
        # Arrange
        controller = GameController()
        mock_console = mock_console.return_value

        messages = ["msg1", "msg2"]
        controller.game_status._system_messages = messages

        # Act
        controller._display_messages()

        # Assert
        mock_console.display_message.assert_any_call("msg1")
        mock_console.display_message.assert_any_call("msg2")
        self.assertEqual(mock_console.display_message.call_count, 2)
        self.assertEqual(controller.game_status.get_messages(), [])

    @patch('src.controller.game_controller.ConsoleView')
    def test_update_full_state(self, mock_console):
        controller = GameController()
        mock_console = mock_console.return_value

        controller._update_full_state()

        mock_console.display_player_state.assert_called_once_with(
            player_health=100, player_attack=1, items=[]
        )
        mock_console.display_board.assert_called_once()

    @patch('src.controller.game_controller.ConsoleView')
    def test_register_callback(self, mock_console):
        """
        Given a callback has been registered
        When the callbacks are processed
        Then the user is asked for input, and callbacks are cleared
        """
        # Arrange
        controller = GameController()
        mock_console = mock_console.return_value
        mock_callback = Mock()

        # Act
        controller.register_callback(
            "enter any option",
            ['1', '2'],
            mock_callback
        )

        # Assert
        self.assertEqual(1, len(controller.callbacks), )

        # Act
        controller._process_callbacks()

        # Assert
        mock_console.get_input.assert_any_call("enter any option", ['1', '2'])
        mock_callback.assert_called_once()
        self.assertEqual(0, len(controller.callbacks))

    @patch('src.controller.game_controller.GameController.run_game')
    def test_begin_game(self, mock_run_game):
        controller = GameController()
        controller.game_status.post_message = Mock()

        controller.begin_game()

        controller.game_status.post_message.assert_called_once_with(
            MessageCode.WELCOME
        )
        mock_run_game.assert_called_once()

    def test_run_game_loop(self):
        controller = GameController()

        # Patch turn methods
        controller.the_turn.start_turn = Mock()
        controller.the_turn.continue_turn = Mock()
        controller.the_turn.end_turn = Mock()
        controller.the_turn.is_waiting_for_callback = Mock(side_effect=[False])

        # Patch internal methods to avoid side effects
        controller._display_messages = Mock()
        controller._update_full_state = Mock()
        controller._process_callbacks = Mock()

        def stop_loop():
            controller.game_status.trigger_game_over(
                GameOverConditions.WIN_TOTEM_BURIED
            )

        controller._process_callbacks.side_effect = stop_loop

        controller.run_game()

        controller.the_turn.start_turn.assert_called_once()
        controller.the_turn.continue_turn.assert_called_once()
        controller.the_turn.end_turn.assert_called_once()
