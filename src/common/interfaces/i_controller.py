from abc import ABC, abstractmethod
from typing import Any, Callable


class IController(ABC):
    @abstractmethod
    def begin_game(self):
        pass

    @abstractmethod
    def run_game(self):
        pass

    @abstractmethod
    def register_callback(
            self,
            prompt: str,
            options: list,
            callback: Callable[[Any], None]
    ):
        pass
