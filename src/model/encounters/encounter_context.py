from src.common import IPlayer, IGamePieces, IEncounter


class EncounterContext:
    def __init__(self, player: IPlayer, game_pieces: IGamePieces):
        self.__player = player
        self.__game_pieces = game_pieces
        self.__current_encounter = None

    def handle_encounter(self):
        if self.__current_encounter is not None:
            try:
                self.__current_encounter.handle_encounter(
                    self.__player,
                    self.__game_pieces
                )
            except TypeError:
                self.__current_encounter.handle_encounter(self.__player)

    def set_encounter(self, encounter: IEncounter):
        self.__current_encounter = encounter

    def unset_encounter(self):
        self.__current_encounter = None
