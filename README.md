\# Lost in the Wild: Expedition Rescue Network — Food Delivery Wars



BWS21103 Data Structure and Algorithms — Group Project

Topic 6: Food Delivery Wars



\## Team



\- NUR AQMAR NAJWA BINTI MOHD AZLI (AW250099)

\- ADRIANA SYAWALNIE BINTI ABDUL AZIZ (AW250053)

\- ASYAHIRAH BATRISYIA BINTI ABDUL RAHMAN (AW250063)

\- NUR ATIKAH BINTI ZAINI (AW250037)



\## Files



\- main.py — console application and nine-option menu

\- data\_loader.py — CSV loading and validation

\- sorting.py — insertion sort and merge sort

\- searching.py — linear search and binary search

\- graph.py — adjacency-list construction and trail-status updates

\- pathfinding.py — DFS, BFS, Dijkstra, path\_cost

\- public\_checker.py — supplied visible tests

\- generate\_dataset.py — deterministic dataset generator

\- locations.csv, trails.csv — demonstration dataset

\- design\_document.md — completed design document

\- expedition\_log.md — development and AI-use log

\- report.pdf — project report



\## How to Run



\### Run the public checker (tests)

python public\_checker.py



Expected: all 5 tests pass.



\### Run the application

python main.py



Menu options 1-9 allow displaying data, sorting, searching, DFS, BFS, Dijkstra, trail close/reopen with recalculation, performance experiment, and exit.



\### Optional: generate performance datasets

python generate\_dataset.py 100 locations\_100.csv

python generate\_dataset.py 1000 locations\_1000.csv

python generate\_dataset.py 10000 locations\_10000.csv



\## Notes



\- Do not rename the required modules or functions; instructor checkers import them by name.

\- CSV column names remain as published in the brief.

\- sorted(), list.sort(), and bisect are not used inside assessed functions.

\- heapq is used in Dijkstra and collections.deque in BFS, both permitted by the brief.

