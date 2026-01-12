


class EncounterContext:
    def __init__(self, player):
        self.__player = player
        self.__current_encounter = None

    def handle_encounter(self):
        if self.__current_encounter is not None:
            self.__current_encounter.handle_encounter(self.__player)

    def set_encounter(self, encounter):
        self.__current_encounter = encounter

    def unset_encounter(self):
        self.__current_encounter = None
