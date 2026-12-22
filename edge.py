# Stores the nodes for each edge
class Edge:
    def __init__(self, node1, node2):
        self.startNode = node1
        self.endNode = node2

    def __str__(self):
        return f"{self.startNode.getId()} {self.endNode.getId()}"
