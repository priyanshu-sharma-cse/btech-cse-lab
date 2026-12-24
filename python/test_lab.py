import unittest
from dsa import (bubble_sort, merge_sort, quick_sort, binary_search, Stack,
                 Queue, LinkedList, BST, bfs, dfs, dijkstra, knapsack, lcs)
from networks import (subnet_info, crc_remainder, crc_check, hamming_encode,
                      sliding_window, leaky_bucket)

class TestDSA(unittest.TestCase):
    def test_sorts(self):
        data = [5, 2, 9, 1, 7, 2]
        for fn in (bubble_sort, merge_sort, quick_sort):
            self.assertEqual(fn(data), sorted(data))
    def test_binary_search(self):
        self.assertEqual(binary_search([1, 3, 5, 7], 5), 2)
        self.assertEqual(binary_search([1, 3, 5, 7], 4), -1)
    def test_stack_queue(self):
        s = Stack(); s.push(1); s.push(2); self.assertEqual(s.pop(), 2)
        q = Queue(); q.enqueue(1); q.enqueue(2); self.assertEqual(q.dequeue(), 1)
    def test_linked_list_reverse(self):
        ll = LinkedList()
        for x in [1, 2, 3]: ll.append(x)
        ll.reverse(); self.assertEqual(ll.to_list(), [3, 2, 1])
    def test_bst(self):
        t = BST()
        for x in [5, 3, 8, 1]: t.insert(x)
        self.assertEqual(t.inorder(), [1, 3, 5, 8])
        self.assertTrue(t.contains(8)); self.assertFalse(t.contains(9))
    def test_graphs(self):
        g = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
        self.assertEqual(bfs(g, "A"), ["A", "B", "C", "D"])
        self.assertEqual(dfs(g, "A")[0], "A")
        self.assertEqual(dijkstra({"A": [("B", 1), ("C", 4)], "B": [("C", 2)], "C": []}, "A")["C"], 3)
    def test_dp(self):
        self.assertEqual(knapsack([1, 3, 4], [15, 20, 30], 4), 35)
        self.assertEqual(lcs("abcde", "ace"), 3)

class TestNetworks(unittest.TestCase):
    def test_subnet(self):
        info = subnet_info("192.168.1.10/24")
        self.assertEqual(info["network"], "192.168.1.0")
        self.assertEqual(info["total_hosts"], 254)
    def test_crc(self):
        data, gen = "100100", "1101"
        codeword = data + crc_remainder(data, gen)
        self.assertTrue(crc_check(codeword, gen))
    def test_hamming(self):
        self.assertEqual(len(hamming_encode("1011")), 7)
    def test_sliding_window(self):
        tx, delivered = sliding_window([0, 1, 2, 3], 2, drop_once={1})
        self.assertEqual(delivered, [0, 1, 2, 3]); self.assertGreater(tx, 4)
    def test_leaky_bucket(self):
        self.assertEqual(leaky_bucket([5], 4, 2), [(2, 1)])

if __name__ == "__main__":
    unittest.main()
