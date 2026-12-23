from .BattleStrategy import BattleStrategy
from ex3.creature import Creature
from ex3.TransformCapability import TransformCapability
from .InvalidCreatureException import InvalidCreatureException


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        if not isinstance(creature, TransformCapability):
            raise InvalidCreatureException(f"Invalid Creature "
                                           f"'{creature.get_name()}' "
                                           "for this aggressive strategy")

        print(creature.transform())
        print(creature.attack())
        print(creature.revert())
