
class InvalidCreatureException(Exception):
    def __init__(self, error: str = "Invalid Creature"):
        super().__init__(error)
