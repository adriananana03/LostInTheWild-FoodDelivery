# Expedition Log

Record meaningful development decisions throughout the project. Add rows as needed.

|Date|Member|Problem or decision|AI/tool assistance used|Accepted, modified, or rejected?|Evidence and reason|
|-|-|-|-|-|-|
|22/10/2026	|All|Received project brief and chose Topic 6: Food Delivery Wars; kept CSV fields, module names and signatures as published|Read companion sheet and brief|Accepted|Brief requires data contract and signatures to stay unchanged|
|24/10/2026|All|Chose undirected adjacency list instead of adjacency matrix|Discussed representation options|Accepted list, rejected matrix|Sparse network (15 locations, 23 open trails); O(V+E) space, faster neighbour iteration|
|01/11/2026		|Adriana|Implemented linear\_search and binary\_search|Used AI to understand binary search midpoint logic and duplicate handling|Modified|Added expansion around binary search match to collect all duplicates, tested risk\_level=2 returns 4 matches|
|06/11/2026|Adriana|Implemented insertion\_sort and merge\_sort|Used AI to explain how insertion sort works, then wrote code based on notes|Modified|Rejected AI suggestion to use sorted() inside merge\_sort (prohibited by brief), implemented divide-and-conquer with stable merge, verified input list unchanged and equal keys keep order|
|15/11/2026|Nur Aqmar|Implemented build\_graph and update\_trail\_status|Used AI to explain undirected edge storage in adjacency list|Accepted|Isolated L15 kept as empty dict, closed L13-L14 skipped, reopening adds edge|
|22/11/2026|Asyahirah|Implemented dfs, bfs\_shortest\_path, path\_cost|Used AI to understand BFS queue and predecessor reconstruction|Modified|BFS uses collections.deque and predecessor map, tested L01 to L10 gives 4 segments|
|29/11/2026|Nur Atikah|Implemented dijkstra for distance, travel\_time, danger\_score|Used AI to understand priority queue and settled-vertex logic|Modified|Used heapq as permitted; invalid weight raises ValueError|
|06/12/2026|All|Integrated nine-option menu in main.py|Used AI to suggest menu structure, adjusted wording for Food Delivery theme|Accepted|Tested options 1-9 manually with demo CSV|
|13/12/2026|All|Trail closure test: closed L01-L09 and recalculated|Manual test|Accepted|Previous route L01-L09 replaced by L01-L02-L05-L09 with cost 7.30, graph rebuilt|
|17/12/2026|Nur Atikah|Performance experiment on 100, 1000, 10000 records|Used AI to plan how to count comparisons alongside timing|Accepted|n=10000 insertion about 6.0s vs merge about 0.04s; timing noisy so comparison count also used|
|21/12/2026|All|Prepared report, design document, README and ZIP|Used AI to review draft wording and check against brief|Modified|All text reviewed and checked against brief before submission|
|23/12/2026|All|Final check: public checker passes, ZIP ready|Manual test|Accepted	|All 5 public tests ok, ZIP contains all required deliverables|

## 

## AI-use summary



1\. Which parts were substantially shaped by AI assistance?

AI was mainly used for explanation and understanding rather than writing final code: explaining how each algorithm works, clarifying midpoint and expansion logic in binary search, explaining queue and predecessor reconstruction for BFS, and explaining priority queue behaviour in Dijkstra. It was also used to review draft documentation wording and suggest edge cases to test. All final code and text were written and verified by the team.



2\. Identify one AI suggestion that was incorrect, unsafe, inefficient, or unsuitable.

When discussing merge sort, AI suggested using Python built-in sorted() inside the function. That would have been unsuitable because the brief prohibits sorted() in assessed sorting functions and it would fail the accuracy criterion.



3\. How did the team test and correct it?

We rejected that suggestion and wrote merge sort manually using divide-and-conquer. We tested stability with duplicate risk\_level records and checked non-mutation with the public checker.



4\. Which core algorithms can each member trace without assistance?

All four members can trace insertion sort, merge sort, linear search, binary search, DFS, BFS, Dijkstra and path\_cost on the demo dataset, including the queue, stack, priority queue and predecessor chain.



5\. What human design decision most improved the final system?

Keeping one consistent adjacency-list structure so build\_graph output works directly with DFS, BFS, Dijkstra and path\_cost, and rebuilding the graph after every trail-status change so routes always reflect current conditions.



