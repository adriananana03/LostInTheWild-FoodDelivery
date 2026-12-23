# \# Design Document: Lost in the Wild — Food Delivery Wars

# 

# \## Team

# 

# \- NUR AQMAR NAJWA BINTI MOHD AZLI (AW250099)

# \- ADRIANA SYAWALNIE BINTI ABDUL AZIZ (AW250053)

# \- ASYAHIRAH BATRISYIA BINTI ABDUL RAHMAN (AW250063)

# \- NUR ATIKAH BINTI ZAINI (AW250037)

# 

# \## 1. Module responsibilities

# 

# \- data\_loader.py reads locations.csv and trails.csv, converts numeric fields, and validates input.

# \- sorting.py implements insertion\_sort, merge\_sort, and sort\_records (stable, non-mutating).

# \- searching.py implements linear\_search and binary\_search (returns all exact matches).

# \- graph.py implements build\_graph (undirected adjacency list, isolated vertices kept, only open trails) and update\_trail\_status.

# \- pathfinding.py implements dfs, bfs\_shortest\_path, dijkstra, and path\_cost.

# \- main.py runs the nine-option menu and rebuilds the graph after trail changes.

# 

# \## 2. Data representation

# 

# Location record example:

# location\_id = "L01", name = "Pine Gate", type = "trailhead", elevation = 120, risk\_level = 1, supplies = \["water", "radio"]

# 

# Trail record example:

# source = "L01", destination = "L02", distance = 2.4, travel\_time = 35.0, danger\_score = 1.0, status = "open"

# 

# \## 3. Graph representation

# 

# Undirected adjacency list: graph\[vertex]\[neighbour] = {distance, travel\_time, danger\_score}. Isolated vertices appear with empty dictionaries.

# 

# \## 4. Algorithm plan

# 

# Insertion sort, merge sort (stable, non-mutating). Linear search (all matches), binary search (ascending list, all duplicates). DFS (reachable vertices), BFS (fewest edges), Dijkstra (min cost by distance, travel\_time, or danger\_score), path\_cost (sum along path).

# 

# \## 5. Integration plan

# 

# main.py loads CSV data, builds graph, runs menu. Option 7 closes or reopens a trail, rebuilds the graph, recalculates routes, and prints whether the previous route is unavailable or changed.

# 

# \## 6. Testing plan

# 

# Empty and single inputs, duplicate keys, reverse-sorted input, isolated vertex L15, closed trail L13-L14, unreachable destination, invalid identifiers/keys/statuses/weights, performance experiment on 100, 1000, and 10000 records.

# 

# \## 7. Team responsibilities

# 

# All four members share sorting, searching, graph, pathfinding, testing, documentation, and live defence. Each member can trace every algorithm.

