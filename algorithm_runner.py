from maxcut_algorithms import MaxCutAlgorithms
from rgg_reader import RggReader


rgg = RggReader("graphs/graph_100.txt")

nodes, edges = rgg.read_rgg_graph()

answer = MaxCutAlgorithms.sahni_gonzalez(nodes, edges)

print(answer)
