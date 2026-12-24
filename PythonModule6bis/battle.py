from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex3.creature import Creature


def test_factory(factory: CreatureFactory) -> None:
    print("Testing factory")

    base: Creature = factory.create_base()
    evolved: Creature = factory.create_evolved()

    print(base.describe())
    print(base.attack())

    print(evolved.describe())
    print(evolved.attack())


def test_battle(factory1: CreatureFactory, factory2: CreatureFactory) -> None:
    print("Testing battle")

    creature1: Creature = factory1.create_base()
    creature2: Creature = factory2.create_base()

    print(creature1.describe())
    print(" vs.")
    print(creature2.describe())
    print(" fight!")
    print(creature1.attack())
    print(creature2.attack())


if __name__ == "__main__":
    flame_factory: CreatureFactory = FlameFactory()
    transform_factory: CreatureFactory = TransformCreatureFactory()

    test_factory(flame_factory)
    print()

    test_factory(transform_factory)
    print()

    test_battle(flame_factory, transform_factory)
