from node import Node
from edge import Edge

class GraphMethods:
    """Graph operations and helper methods.

    Contains many graph operations and helper methods used to perform several different 
    Max-Cut algorithms.
    """

    @staticmethod
    def edges_for_node(node: Node, edges: list[Edge]):
        """Returns every edge which connects to 'node'.

        Args:
            node: The node for which you are trying to find its edges, an instance of the Node
                class.
            edges: The set of edges for which you are trying to find the edges which connect
                to the node.
        """
        incident_edges = []
        for edge in edges:
            if (edge.startNode == node or edge.endNode == node):
                incident_edges.append(edge)

        return incident_edges
