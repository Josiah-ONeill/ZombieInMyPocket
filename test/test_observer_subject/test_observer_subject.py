import unittest
from unittest.mock import Mock

from src.model.game_status import GameStatus
from src.model.player import Player
from src.model.game_time import GameTime


class TestObserverSubject(unittest.TestCase):
    def setUp(self):
        pass

    def test_game_status_notify_observer(self):
        mock_observer = Mock()
        mock_player = Mock()
        mock_time = Mock()

        subject = GameStatus(mock_player, mock_time)
        subject.attach(mock_observer)

        subject.notify()

        mock_observer.update.assert_called()


    def test_subject_detach(self):
        mock_observer = Mock()
        mock_player = Mock()
        mock_time = Mock()

        subject = GameStatus(mock_player, mock_time)
        subject.attach(mock_observer)
        subject.detach(mock_observer)

        subject.notify()

        mock_observer.update.assert_not_called()


    def test_player_notify_observer_when_changed(self):
        mock_observer = Mock()

        player = Player()
        player.attach(mock_observer)

        player.take_damage(1)

        mock_observer.update.assert_called()


    def test_time_notify_observer_when_changed(self):
        mock_observer = Mock()

        time = GameTime()
        time.attach(mock_observer)

        time.increase_current_time()

        mock_observer.update.assert_called()


    def test_player_health_triggers_game_over(self):
        player = Player()
        player.take_damage(100)
        mock_time = Mock(spec=GameTime)

        game_status = GameStatus(player, mock_time)
        # GameStatus update observes player
        game_status.update()

        self.assertTrue(game_status.is_game_over)