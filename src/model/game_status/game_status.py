from src.common import (
    IGameStatus,
    IObserver,
    ISubject,
    IPlayer,
    ITime,
    MessageCode,
    GameOverConditions)


class GameStatus(IGameStatus, IObserver, ISubject):

    _MESSAGE_MAP = {
        MessageCode.WELCOME:
            "Welcome",
        MessageCode.ROOM_CHANGED:
            "Current Room {}",
        MessageCode.HEALTH_GAINED:
            "+{} Health gained",
        MessageCode.ENTERED_GRAVEYARD:
            "Resolve a new card to bury the totem.",
        MessageCode.ENTERED_EVIL_TEMPLE:
            "Resolve a new card to find the totem.",
        MessageCode.STORAGE_ROOM_PROMPT:
            "You may draw another card for a chance to get an item.",
        MessageCode.LOW_HEALTH_WARNING:
            "Low Health!",
        MessageCode.TIME_WARNING:
            "Time running low!",
        MessageCode.ITEM_ACQUIRED:
            "New item: {}",
        MessageCode.ZOMBIE_DOOR_CREATED:
            "A zombie door has been created on the {} wall",
        MessageCode.INVALID_COWER_MOVE:
            "You cannot cower during a zombie door attack"
    }

    def __init__(
            self,
            player: IPlayer | ISubject,
            time: ITime | ISubject
    ) -> None:
        self._is_game_over: bool = False
        self._game_over_condition: str | None = None
        self._system_messages: list[str] = []
        self._player = player
        self._time = time
        ISubject.__init__(self)
        self._player.attach(self)
        self._time.attach(self)

    def update(self):
        self.check_win_or_loss()

    def check_win_or_loss(self):
        if self._time.get_current_time == 12:
            self.trigger_game_over(GameOverConditions.LOSE_OUT_OF_TIME)
        elif self._player.get_health() <= 0:
            self.trigger_game_over(GameOverConditions.LOSE_PLAYER_DIED)
        elif self._player.has_totem:
            # Update to check if totem is buried
            self.trigger_game_over(GameOverConditions.WIN_TOTEM_BURIED)

    @property
    def is_game_over(self) -> bool:
        return self._is_game_over

    @property
    def game_over_condition(self) -> GameOverConditions | None:
        return self._game_over_condition

    def get_messages(self) -> list[str]:
        return self._system_messages

    def clear_messages(self) -> None:
        self._system_messages.clear()

    def trigger_game_over(self, condition: GameOverConditions) -> None:
        self._is_game_over = True
        self._game_over_condition = condition
        self.notify()

    def reset(self) -> None:
        """Resets for new game."""
        self._is_game_over = False
        self._game_over_condition = None
        self.clear_messages()
        self.notify()

    def post_message(self, code: MessageCode, *args) -> None:
        message_template = self._MESSAGE_MAP.get(code, "Unknown system event.")
        try:
            message = message_template.format(*args)
            self._system_messages.append(message)
        except IndexError:
            self._system_messages.append(
                f"Error formatting message for code {
                    code
                }. Arguments may be missing."
            )
        self.notify()
