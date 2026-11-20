# Stores the coordinate of each node in a RGG
class Node:
  def __init__(self, x, y):
    self.x = x
    self.y = y

  def getCoordinate(self):
    return (self.x, self.y)
  