from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, typee: str) -> None:
        self._name: str = name
        self._type: str = typee

    def get_name(self) -> str:
        return self._name

    @abstractmethod
    def attack(self) -> str:
        pass

    def describe(self) -> str:
        return f"{self._name} is a {self._type} type Creature"
