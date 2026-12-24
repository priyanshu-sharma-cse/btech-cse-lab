# DBMS + OS — revision notes

## DBMS
- **Normalisation:** 1NF atomic values, 2NF no partial dependency, 3NF no
  transitive dependency, BCNF every determinant is a candidate key.
- **ACID:** Atomicity, Consistency, Isolation, Durability — transaction rules.
- **Keys:** primary (unique + not null), foreign (references another table),
  candidate (could be primary), superkey (any unique set).
- **Joins:** inner = matching rows only; left = all left rows + matches;
  full = all rows from both sides.

## Operating Systems
- **Process vs thread:** process has its own memory; threads share memory.
- **Scheduling:** FCFS, SJF (shortest first), Round Robin (time quantum),
  Priority. Starvation = a process waits forever; aging fixes it.
- **Deadlock:** mutual exclusion + hold-and-wait + no preemption + circular
  wait. Banker's algorithm avoids it.
- **Paging:** virtual memory in fixed pages; page fault = page not in RAM.
  LRU/FIFO/Optimal decide which page to replace.
