from graph_methods import GraphMethods

class MaxCutAlgorithms:
    def sahni_gonzalez(nodes, edges):
        set_a = []
        set_b = []

        # Assign each node into a set (A or B)
        for i in range(len(nodes)):
            node = nodes[i]
            
            set_a_penalty = 0
            set_b_penalty = 0

            # Determine the penalty of assigning a node in each iteration to A and B
            edges_to_set_a = GraphMethods.edges_for_node(node, set_a)
            edges_to_set_b = GraphMethods.edges_for_node(node, set_b)

            set_a_pcenalty = len(edges_to_set_a)
            set_b_penalty = len(edges_to_set_b)

            # Assign node to set with least penalty
            if (set_a_penalty < set_b_penalty):
                set_a.append(node)
            else:
                set_b.append(node)
        
        # Return set of nodes
        return set_a
