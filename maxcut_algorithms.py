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
            edges_to_node = GraphMethods.edges_for_node(node, edges)

            for edge in edges_to_node:
                if len(set_a) > 0:
                    if edge.startNode in set_a or edge.endNode in set_a:
                        set_a_penalty += 1

                if len(set_b) > 0:
                    if edge.startNode in set_b or edge.endNode in set_b:
                        set_b_penalty += 1

            # Assign node to set with least penalty
            if set_a_penalty < set_b_penalty:
                set_a.append(node)
            else:
                set_b.append(node)
        
        # Return set of nodes
        return set_a
