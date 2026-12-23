from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import BattleStrategy, AggressiveStrategy, NormalStrategy
from ex3.creature import Creature


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved\n")

    try:
        for i in range(len(opponents)):
            for j in range(i + 1, len(opponents)):
                factory1: CreatureFactory = opponents[i][0]
                strategy1: BattleStrategy = opponents[i][1]
                factory2: CreatureFactory = opponents[i][0]
                strategy2: BattleStrategy = opponents[j][1]

                creature1: Creature = factory1.create_base()
                creature2: Creature = factory2.create_base()

                print("* Battle *")
                print(creature1.describe())
                print(" vs.")
                print(creature2.describe())
                print(" now fight!")

                strategy1.act(creature1)
                strategy2.act(creature2)

                print()

    except Exception as error:
        print("Battle error, aborting tournament:", error)


if __name__ == "__main__":
    flame_factory: FlameFactory = FlameFactory()
    transform_factory: TransformCreatureFactory = TransformCreatureFactory()

    normal: NormalStrategy = NormalStrategy()
    aggressive: AggressiveStrategy = AggressiveStrategy()

    print("Tournament 0 (basic)")
    print(" [ (Flameling+Normal), (Shiftling+Aggressive) ]")

    battle([
        (flame_factory, normal),
        (transform_factory, aggressive)
    ])

    print()

    print("Tournament 1 (error)")
    print(" [ (Shiftling+Aggressive), (Flameling+Aggressive) ]")

    battle([
        (transform_factory, aggressive),
        (flame_factory, aggressive)
    ])
