# BTech CSE Lab

Clean, tested implementations of core B.Tech CSE concepts — the same topics
asked in viva, exams and internship interviews: **DSA (Python + Java)** and
**Computer Networks**, plus short DBMS/OS revision notes.

## What's inside
| Folder | Topics |
|---|---|
| `python/dsa.py` | Sorting, searching, stack, queue, linked list, BST, BFS/DFS, Dijkstra, knapsack, LCS |
| `python/networks.py` | Subnet calculator, CRC, Hamming code, sliding window, leaky bucket |
| `java/` | Sorting/searching and stack/queue/linked-list in Java |
| `notes/` | Computer Networks, DBMS and OS one-page revision notes |

## Run the tests
```bash
python -m unittest discover -s python -p "test_*.py" -v
```

## Why this repo
I learn a concept properly only when I can implement it, test it, and explain
its time/space complexity. Every function here is small, named clearly, and
covered by a test in `python/test_lab.py`.

Author: Priyanshu Kumar Sharma — B.Tech CSE, Assam down town University.
