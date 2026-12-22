from itertools import islice
from node import Node
from edge import Edge
import random


class RggReader:
    def __init__(self, filepath: str):
        self.filename = filepath

    def read_rgg_graph(self):
        # Stores the list of nodes and edges read from the file
        nodes = []
        edges = []

        # Assumes file doesn't contain coords
        has_coords = False

        with open(self.filename, "r", encoding="utf-8") as file:
            header = file.readline().rstrip("\n")
            info_header = file.readline().rstrip("\n").split()

            # Check if file contains coords
            if len(info_header) == 3:  # noqa: SIM102
                if info_header[2] == "COORDS":
                    has_coords = True

            # Adds the nodes with coords if the file type contains them, if not just 
            # instantiates nodes without coordinates
            if has_coords:
                i = 1
                for line in islice(file, int(info_header[0])):
                    clean_line = line.rstrip("\n").split()
                    nodes.append(Node(float(clean_line[1]), float(clean_line[2]), i))
                    i += 1
            else:
                i = 1
                for line in islice(file, int(info_header[0])):
                    clean_line = line.rstrip("\n").split()
                    nodes.append(Node(random.random(), random.random(), i))
                    i += 1
                
            # Adds the edges if the file type contains them
            for line in file:
                clean_line = line.rstrip("\n").split()
                edges.append(Edge(nodes[int(clean_line[0]) - 1], nodes[int(clean_line[1]) - 1]))

        return (nodes, edges)
  