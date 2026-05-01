## Network Visualization

![Network Graph](results/network_visualization.png)

# E-commerce Delivery Route Optimization Using Shortest Path Algorithm

## 1. Real-World Problem Context

E-commerce companies need to deliver products from warehouses to customers through distribution hubs. Selecting inefficient routes may increase transportation costs, delivery time, and operational inefficiency.

This project models a simplified e-commerce delivery network and aims to optimize the delivery route from a central warehouse to a target customer.

---

## 2. Problem Definition

The problem is formulated as a network optimization problem. The objective is to determine the shortest path between a source node (Warehouse) and a target node (Customer_3).

Each connection between locations has an associated distance value, representing transportation cost or travel time. The goal is to minimize the total distance.

---

## 3. Network Model

The system is modeled as a graph using the NetworkX library.

- The graph is undirected.
- Nodes represent physical locations.
- Edges represent transportation connections.
- Edge weights represent distance (cost/time proxy).

The model allows us to apply shortest path optimization techniques.

---

## 4. Nodes and Edges

### Nodes

- Warehouse
- Hub_A
- Hub_B
- Hub_C
- Customer_1
- Customer_2
- Customer_3

Total nodes: 7 

---

### Edges

The dataset includes 10 edges, satisfying the requirement of at least 8 edges.

Edges are stored in:
data/network_data.csv


---

### Data Description

The dataset contains the following columns:

- **source**: starting node of the connection  
- **target**: destination node  
- **distance**: distance between two nodes  

The distance value is used as the edge weight and represents transportation cost or travel time in the delivery network.

---

## 5. Selected Algorithm

The Shortest Path Algorithm is used to solve the problem.

- Implemented using NetworkX
- Based on Dijkstra's algorithm
- Finds the minimum total distance path

Parameters:
- Source: Warehouse
- Target: Customer_3
- Weight: distance

---

## 6. Python Implementation

The project is implemented in Python using the following libraries:

- pandas → for reading CSV data  
- networkx → for graph modeling and optimization  
- matplotlib → for visualization  

Steps:
1. Read CSV file
2. Create graph
3. Add nodes and edges
4. Apply shortest path algorithm
5. Visualize network
6. Save results

---

## 7. Results

The shortest path from Warehouse to Customer_3 is:

Warehouse → Hub_B → Customer_1 → Customer_3

Total distance: 16


Outputs:
- Graph visualization: `results/network_visualization.png`
- Text output: `results/solution_output.txt`

---

## 8. Managerial Interpretation

The results indicate that the optimal delivery route is through Hub_B and Customer_1 before reaching Customer_3.

From a managerial perspective:
- Minimizes transportation cost
- Improves delivery efficiency
- Optimizes logistics planning
- Reduces operational waste

This demonstrates how network optimization techniques can support decision-making in logistics systems.

---

## 9. How to Run the Code

Install required libraries:

bash
pip install pandas networkx matplotlib

Run the project:
python src/solution.py

---

## 10. References

See detailed references in:
references/references.md

Main sources:

NetworkX Documentation: https://networkx.org
pandas Documentation: https://pandas.pydata.org
matplotlib Documentation: https://matplotlib.org
Python Documentation: https://docs.python.org


