from node import Node
from edge import Edge
import random
import math


class RggGenerator:
  # Represents the disk drawn around each node such that any other nodes within this disk
  #  will be connected to it
  distance = 2


  # Calculates the Euclidean distance between node1 and node2 and if the distance is less
  # than or equal to 'distance', then it return true, otehrwise it returns false
  def has_edge(node1: Node, node2: Node):
    node_distance = math.dist(node1.getCoordinate(), node2.getCoordinate())

    return node_distance <= RggGenerator.distance

  # Generates a RGG with 'num_nodes' many nodes.
  # The graph is enclosed in a 2D unit cube [0, 1]^2
  def generate_graph(num_nodes : int):
    # Create each node and assign it a coordinate
    nodes = []

    for i in range(num_nodes):
      random_x = random.random()
      random_y = random.random()

      current_node = Node(random_x, random_y, i + 1)
      nodes.append(current_node)

    # Iterate through each node and assign it an edge

    # Stores the list of nodes to consider for adding new edges, in order to prevent
    # duplicate edges from being formed
    nodes_to_consider = nodes.copy()

    # Stores the list of every edge generated for the graph
    edges = []

    for i in range(len(nodes)):
      for j in range(len(nodes_to_consider)):
        if RggGenerator.has_edge(nodes[i], nodes_to_consider[j]):
          edges.append(Edge(nodes[i], nodes_to_consider[j]))

      nodes_to_consider.remove(nodes[i])
      
    # Exports this graph into file
    

RggGenerator.generate_graph(10)
