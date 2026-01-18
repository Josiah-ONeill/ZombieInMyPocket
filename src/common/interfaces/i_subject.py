from abc import ABC
from typing import List

from .i_observer import IObserver


class ISubject(ABC):
    def __init__(self):
        self._observers: List[IObserver] = []


    def attach(self, observer: IObserver):
        self._observers.append(observer)


    def detach(self, observer: IObserver):
        self._observers.remove(observer)


    def notify(self):
        for observer in self._observers:
            observer.update()
