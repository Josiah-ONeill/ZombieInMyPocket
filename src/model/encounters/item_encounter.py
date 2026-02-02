from src.common import IEncounter, IPlayer, IGamePieces


class ItemEncounter(IEncounter):
    """Handles Item Encounters"""
    def handle_encounter(self, player, game_pieces: IGamePieces = None):
        if not isinstance(player, IPlayer):
            raise TypeError("Health Encounter can only be handled by a Player")
        if game_pieces is None:
            raise TypeError("Game pieces cannot be None")
        player.add_item_to_inventory(
            game_pieces.draw_dev_card().get_item()
        )
