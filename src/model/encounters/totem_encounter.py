
from src.common import IEncounter, IPlayer, IGamePieces
from .encounter_context import EncounterContext


class TotemEncounter(IEncounter):
    """Handles Totem Encounters"""
    def __init__(self, new_totem_available: bool):
        self.totem_state = new_totem_available
        self.__local_encounter_context: EncounterContext | None = None

    def handle_encounter(
            self, player: IPlayer, game_pieces: IGamePieces = None
    ):
        self.__local_encounter_context = EncounterContext(player, game_pieces)

        self.run_encounter(self.get_encounter(game_pieces))

        if player.has_totem and not self.totem_state:
            # in the Graveyard?
            # win???
            # Observer Subject?
            # print("You won, I think")?
            pass
        else:
            # in the Temple?
            player.set_has_totem(True)

    @staticmethod
    def get_encounter(game_pieces):
        the_dev_card = game_pieces.draw_dev_card()
        return the_dev_card.get_encounter()

    def run_encounter(self, the_encounter):
        self.__local_encounter_context.set_encounter(the_encounter)
        self.__local_encounter_context.handle_encounter()
