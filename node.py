# Stores the coordinate of each node in a RGG
class Node:
    def __init__(self, x: float, y: float, id: int):
        self.x = x
        self.y = y

        # Stores the id that each node will be referred to as
        self.id = id

    def getCoordinate(self):
        return (self.x, self.y)

    def getId(self):
        return self.id
    