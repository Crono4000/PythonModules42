from .BattleStrategy import BattleStrategy
from ex3.creature import Creature
from .InvalidCreatureException import InvalidCreatureException


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return True

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidCreatureException()

        print(creature.attack())
