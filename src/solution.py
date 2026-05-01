import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

df = pd.read_csv("../data/network_data.csv")

G = nx.Graph()

for _, row in df.iterrows():
    G.add_edge(row["source"], row["target"], weight=row["distance"])

source = "Warehouse"
target = "Customer_3"

shortest_path = nx.shortest_path(G, source=source, target=target, weight="weight")
shortest_distance = nx.shortest_path_length(G, source=source, target=target, weight="weight")

print("Shortest path:", shortest_path)
print("Total distance:", shortest_distance)

pos = nx.spring_layout(G, seed=42)

plt.figure(figsize=(10, 7))
nx.draw(G, pos, with_labels=True, node_size=2500, font_size=9)

edge_labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels)

path_edges = list(zip(shortest_path, shortest_path[1:]))
nx.draw_networkx_edges(G, pos, edgelist=path_edges, width=4)

plt.title("E-commerce Delivery Network - Shortest Path")

plt.savefig("../results/network_visualization.png")
plt.show()

with open("../results/solution_output.txt", "w") as f:
    f.write(f"Shortest path: {shortest_path}\n")
    f.write(f"Total distance: {shortest_distance}\n")