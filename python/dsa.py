"""Core data structures and algorithms. Each function is small and tested."""
from collections import deque
import heapq

def bubble_sort(a):
    a = list(a)
    for i in range(len(a)):
        for j in range(len(a) - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

def merge_sort(a):
    a = list(a)
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left, right = merge_sort(a[:mid]), merge_sort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]

def quick_sort(a):
    a = list(a)
    if len(a) <= 1:
        return a
    pivot = a[len(a) // 2]
    return (quick_sort([x for x in a if x < pivot])
            + [x for x in a if x == pivot]
            + quick_sort([x for x in a if x > pivot]))

def binary_search(a, target):
    """Return index of target in sorted list a, or -1. O(log n)."""
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == target:
            return mid
        if a[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

class Stack:
    def __init__(self): self._items = []
    def push(self, x): self._items.append(x)
    def pop(self):
        if not self._items: raise IndexError("pop from empty stack")
        return self._items.pop()
    def peek(self): return self._items[-1] if self._items else None
    def is_empty(self): return not self._items

class Queue:
    def __init__(self): self._items = deque()
    def enqueue(self, x): self._items.append(x)
    def dequeue(self):
        if not self._items: raise IndexError("dequeue from empty queue")
        return self._items.popleft()
    def is_empty(self): return not self._items

class _Node:
    def __init__(self, value): self.value, self.next = value, None

class LinkedList:
    def __init__(self): self.head = None
    def append(self, value):
        node = _Node(value)
        if not self.head:
            self.head = node; return
        cur = self.head
        while cur.next: cur = cur.next
        cur.next = node
    def to_list(self):
        out, cur = [], self.head
        while cur:
            out.append(cur.value); cur = cur.next
        return out
    def reverse(self):
        prev, cur = None, self.head
        while cur:
            cur.next, prev, cur = prev, cur, cur.next
        self.head = prev

class BST:
    """Binary search tree: insert + inorder traversal (sorted output)."""
    def __init__(self): self.root = None
    def insert(self, value):
        def go(node):
            if node is None: return _Node(value)
            if value < node.value: node.left = go(getattr(node, "left", None))
            elif value > node.value: node.right = go(getattr(node, "right", None))
            return node
        self.root = go(self.root)
    def inorder(self):
        out = []
        def go(node):
            if node is None: return
            go(getattr(node, "left", None)); out.append(node.value)
            go(getattr(node, "right", None))
        go(self.root); return out
    def contains(self, value):
        cur = self.root
        while cur:
            if value == cur.value: return True
            cur = getattr(cur, "left", None) if value < cur.value else getattr(cur, "right", None)
        return False

def bfs(graph, start):
    seen, order, q = {start}, [], deque([start])
    while q:
        node = q.popleft(); order.append(node)
        for nb in graph.get(node, []):
            if nb not in seen:
                seen.add(nb); q.append(nb)
    return order

def dfs(graph, start):
    seen, order = set(), []
    def go(node):
        seen.add(node); order.append(node)
        for nb in graph.get(node, []):
            if nb not in seen: go(nb)
    go(start); return order

def dijkstra(graph, start):
    """graph: {node: [(neighbour, weight), ...]}. Returns shortest distances."""
    dist = {start: 0}; pq = [(0, start)]
    while pq:
        d, node = heapq.heappop(pq)
        if d > dist.get(node, float("inf")): continue
        for nb, w in graph.get(node, []):
            nd = d + w
            if nd < dist.get(nb, float("inf")):
                dist[nb] = nd; heapq.heappush(pq, (nd, nb))
    return dist

def knapsack(weights, values, capacity):
    """0/1 knapsack, dynamic programming. O(n * capacity)."""
    dp = [0] * (capacity + 1)
    for w, v in zip(weights, values):
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[capacity]

def lcs(a, b):
    """Length of longest common subsequence."""
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            dp[i][j] = dp[i-1][j-1] + 1 if a[i-1] == b[j-1] else max(dp[i-1][j], dp[i][j-1])
    return dp[-1][-1]
