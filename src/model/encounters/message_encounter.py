from src.common import IEncounter, IPlayer  # , IGameStatus?


class MessageEncounter(IEncounter):
    """Handles Message Encounters"""
    def __init__(self, new_code):
        self.message_code = new_code

    def handle_encounter(self, player) -> IPlayer:
        pass
