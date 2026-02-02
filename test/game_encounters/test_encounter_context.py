import unittest
from unittest.mock import Mock

from src.common.interfaces import IGamePieces, IPlayer
from src.model.encounters import (
    EncounterContext,
    ItemEncounter,
    HealthEncounter,
    TotemEncounter)


class TestEncounterContext(unittest.TestCase):

    def setUp(self):
        self.mock_game_pieces = Mock(IGamePieces)
        self.mock_player = Mock(IPlayer)
        self.encounter_context = EncounterContext(
            self.mock_player,
            self.mock_game_pieces)

    def test_with_health_encounter(self):
        self.encounter_context.set_encounter(HealthEncounter(1))

        self.encounter_context.handle_encounter()

        self.mock_player.heal.assert_called_once()

    def test_with_item_encounter(self):
        self.encounter_context.set_encounter(ItemEncounter())

        self.encounter_context.handle_encounter()

        self.mock_player.add_item_to_inventory.assert_called_once()

    def test_unset_encounter(self):
        self.encounter_context.set_encounter(ItemEncounter())
        self.encounter_context.unset_encounter()

        self.encounter_context.handle_encounter()

        self.mock_player.add_item_to_inventory.assert_not_called()

    def test_totem_encounter(self):
        self.encounter_context.set_encounter(TotemEncounter(True))

        self.encounter_context.handle_encounter()

        self.mock_game_pieces.draw_dev_card.assert_called_once()
