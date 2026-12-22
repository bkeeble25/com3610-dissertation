from maxcut_algorithms import MaxCutAlgorithms
from graph_methods import GraphMethods
from rgg_reader import RggReader
import time


rgg = RggReader("graphs/graph_coords1000SPARSE.txt")

nodes, edges = rgg.read_rgg_graph()

start = time.perf_counter()

set_a = MaxCutAlgorithms.sahni_gonzalez(nodes, edges)

elapsed = time.perf_counter() - start
print(f"Elapsed time: {elapsed:.4f} seconds")

score = len(GraphMethods.cut_from_edges(set_a, edges))

print(f"Score: {score}, Total: {len(edges)}, Optimality: {score / len(edges)}")
