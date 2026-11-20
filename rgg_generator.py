class RggGenerator:
  # Represents the disk drawn around each node such that any other nodes within this disk
  #  will be connected to it
  distance = 0.2

  # Generates a RGG with 'num_nodes' many nodes.
  # The graph is enclosed in a 2D unit cube [0, 1]^2
  def generate_graph(num_nodes):
    # Create each node and assign it a coordinate
    nodes = []

    for i in range(num_nodes):
      

    # Iterate through each node and assign it an edge

    # Exports this graph into file 
