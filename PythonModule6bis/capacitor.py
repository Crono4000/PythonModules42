from ex3 import TransformCreatureFactory
from ex3.morphagon import Morphagon
from ex3.shiftling import Shiftling


if __name__ == "__main__":
    factory: TransformCreatureFactory = TransformCreatureFactory()

    base: Shiftling = factory.create_base()
    evolved: Morphagon = factory.create_evolved()

    print("Testing Creature with transform capability")

    print(" base:")
    print(base.describe())
    print(base.attack())
    print(base.transform())
    print(base.attack())
    print(base.revert())

    print(" evolved:")
    print(evolved.describe())
    print(evolved.attack())
    print(evolved.transform())
    print(evolved.attack())
    print(evolved.revert())
