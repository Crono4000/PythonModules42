from abc import ABC, abstractmethod


class TransformCapability(ABC):
    transformed: bool = False

    @abstractmethod
    def revert(self) -> str:
        pass

    @abstractmethod
    def transform(self) -> str:
        pass
