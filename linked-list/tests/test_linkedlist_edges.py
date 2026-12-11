import unittest

from src.acc_linkedlist import AccountLinkedList


class TestLinkedListEdges(unittest.TestCase):
    def assert_links(self, bank, expected_ids):
        nodes = []
        current = bank.head
        previous = None
        while current is not None:
            self.assertNotIn(current, nodes, 'Cycle in forward links')
            self.assertIs(current.prev, previous)
            nodes.append(current)
            previous, current = current, current.next

        self.assertEqual([node.user_id for node in nodes], expected_ids)
        self.assertEqual(bank.size, len(nodes))
        self.assertIs(bank.tail, previous)
        if nodes:
            self.assertIsNone(bank.head.prev)
            self.assertIsNone(bank.tail.next)
        else:
            self.assertIsNone(bank.head)
            self.assertIsNone(bank.tail)

        backward = []
        current = bank.tail
        while current is not None:
            self.assertNotIn(current, backward, 'Cycle in backward links')
            backward.append(current)
            current = current.prev
        self.assertEqual(backward, nodes[::-1])
        return nodes

    def make_bank(self, ids, label):
        bank = AccountLinkedList()
        for uid in ids:
            bank.add_user_with_id(
                f'{label}-{uid}', f'address-{label}', f'ssn-{label}-{uid}',
                100 + uid, uid
            )
        return bank

    def test_explicit_id_insertion_at_head_middle_and_tail(self):
        bank = AccountLinkedList()
        ids = []
        for uid in (5, 1, 3, 8, 0, 7):
            with self.subTest(uid=uid):
                account = bank.add_user_with_id(str(uid), '', '', 10, uid)
                ids.append(uid)
                nodes = self.assert_links(bank, sorted(ids))
                self.assertIn(account, nodes)

    def test_delete_head_middle_tail_and_only_node(self):
        bank = self.make_bank([0, 1, 2, 3], 'bank')
        ids = [0, 1, 2, 3]
        for uid in (0, 2, 3, 1):
            with self.subTest(uid=uid):
                removed = bank.find_user(uid)
                bank.delete_user(uid)
                ids.remove(uid)
                self.assert_links(bank, ids)
                self.assertIsNone(removed.prev)
                self.assertIsNone(removed.next)
        account = bank.add_user('restart', '', '', 10)
        self.assertEqual(account.user_id, 0)
        self.assert_links(bank, [0])

    def test_add_user_fills_gaps_then_appends_after_largest_id(self):
        bank = self.make_bank([0, 3], 'bank')
        for expected_id, ids in ((1, [0, 1, 3]), (2, [0, 1, 2, 3]),
                                 (4, [0, 1, 2, 3, 4])):
            with self.subTest(expected_id=expected_id):
                account = bank.add_user('new', '', '', 10)
                self.assertEqual(account.user_id, expected_id)
                self.assert_links(bank, ids)

    def test_merge_edge_cases_preserves_accounts_and_inputs(self):
        cases = [
            ([], [], []),
            ([2, 5], [], [(2, 'A-2'), (5, 'A-5')]),
            ([], [1, 4], [(1, 'B-1'), (4, 'B-4')]),
            ([0, 2], [1, 3], [(0, 'A-0'), (1, 'B-1'), (2, 'A-2'), (3, 'B-3')]),
            ([0], [0], [(0, 'A-0'), (1, 'B-0')]),
            ([0, 2], [0, 2, 5], [(0, 'A-0'), (2, 'A-2'), (5, 'B-5'),
                                      (6, 'B-0'), (7, 'B-2')]),
            ([1, 4, 9], [4], [(1, 'A-1'), (4, 'A-4'), (9, 'A-9'), (10, 'B-4')]),
        ]
        for ids1, ids2, expected in cases:
            with self.subTest(bank1=ids1, bank2=ids2):
                bank1 = self.make_bank(ids1, 'A')
                bank2 = self.make_bank(ids2, 'B')
                originals1 = self.assert_links(bank1, ids1)
                originals2 = self.assert_links(bank2, ids2)
                originals = originals1 + originals2
                snapshots = [(n.user_id, n.name, n.address, n.ssn, n.balance)
                             for n in originals]

                merged = AccountLinkedList().merge_banks(bank1, bank2)
                nodes = self.assert_links(merged, [uid for uid, _ in expected])
                self.assertEqual([(n.user_id, n.name) for n in nodes], expected)
                self.assertCountEqual(
                    [(n.name, n.address, n.ssn, n.balance) for n in nodes],
                    [snapshot[1:] for snapshot in snapshots]
                )
                self.assertEqual(self.assert_links(bank1, ids1), originals1)
                self.assertEqual(self.assert_links(bank2, ids2), originals2)
                self.assertEqual(
                    [(n.user_id, n.name, n.address, n.ssn, n.balance) for n in originals],
                    snapshots
                )
                for node in nodes:
                    self.assertNotIn(node, originals)
                if nodes:
                    nodes[0].balance += 50
                    self.assertEqual([n.balance for n in originals],
                                     [snapshot[4] for snapshot in snapshots])
