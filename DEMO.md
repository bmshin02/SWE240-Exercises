# Heap Assignment: Demo Guide

## Project layout

```
ds_heap/
  node.py                      Node (data, left, right)
  bst.py                       BST: insert, contains, in_order
  heap_builder.py              Task 1: HeapBuilder
  bst_to_heap_transformer.py   Task 2: BSTToHeapTransformer
tests/
  helpers.py                   is_heap / is_complete / values_of checkers
  test_heap_builder.py         Task 1 tests
  test_bst_to_heap_transformer.py   Task 2 tests
```

Run all tests from the project root: `python3 -m unittest -v`

## Background: what is a heap?

A heap is a binary tree with two properties:

- **Shape:** it is *complete*. Every level is full except possibly the last, which fills left to right.
- **Order:** in a min-heap every node is <= its children, so the minimum is at the root. In a max-heap every node is >= its children, so the maximum is at the root.

Because the tree is complete, it can be stored in a plain list. For the node at index `i`:

| Relative | Index |
|----------|-------|
| left child | `2i + 1` |
| right child | `2i + 2` |
| parent | `(i - 1) // 2` |

## Task 1: HeapBuilder

`create_min_heap(values)` and `create_max_heap(values)` take a list of ints and return the root `Node` of a heap (or `None` for an empty list).

### Design

1. **One algorithm, two behaviors.** Both public methods call `_build`, passing a comparison function: `operator.lt` for min-heap, `operator.gt` for max-heap. The heap logic is written once.
2. **Build on a copy of the list.** `_build` copies the input, so the caller's list is never mutated.
3. **`_sift_down(arr, i, n, higher_priority)`** fixes one node. It finds which of {node, left child, right child} should be on top. If it isn't the node, it swaps and repeats from the child's position. It stops when the node is already on top or is a leaf.
4. **`_heapify(arr, higher_priority)`** calls `_sift_down` on every parent, from the last parent `(n - 2) // 2` back to index 0.
5. **`_to_tree(arr)`** creates a `Node` per value and links `left` and `right` using the index formulas. It returns `nodes[0]`.

### Why bottom-up?

When we sift down node `i`, both of its subtrees are already valid heaps. One sift-down is then enough to make the whole subtree valid. Leaves are already one-node heaps, so they are skipped.

### Complexity

- `_heapify` is **O(n)**. Most nodes are near the bottom and sift down only a short distance. Inserting one at a time would be O(n log n).
- `_sift_down` is O(log n) for a single node.
- Building the tree is O(n). Total space is O(n).

### Worked example: min-heap of `[5, 3, 8, 1, 2]`

n = 5, so the last parent is index `(5 - 2) // 2 = 1`. We visit index 1, then index 0.

| Step | Action | List |
|------|--------|------|
| start | | `[5, 3, 8, 1, 2]` |
| i = 1 (value 3) | children 1 and 2; the smallest is 1, so swap | `[5, 1, 8, 3, 2]` |
| i = 0 (value 5) | children 1 and 8; the smallest is 1, so swap | `[1, 5, 8, 3, 2]` |
| continue at i = 1 (value 5) | children 3 and 2; the smallest is 2, so swap | `[1, 2, 8, 3, 5]` |

Resulting tree:

```
        1
      /   \
     2     8
    / \
   3   5
```

## Task 2: BSTToHeapTransformer

`bst_to_min_heap(bst)` and `bst_to_max_heap(bst)` take a `BST` and return the heap's nodes as a list.

### Design

1. **`BST`** (my own class, `bst.py`). `insert` walks down iteratively: it goes left if the value is smaller and right otherwise, so duplicates go right. `in_order` visits left, node, right.
2. **Extract.** `bst.in_order()` returns the values in sorted order.
3. **Build.** The values go into `HeapBuilder.create_min_heap` or `create_max_heap`. This reuses Task 1.
4. **Return the list.** A level-order (BFS) traversal of the heap gives the `List[Node]`. A heap is a complete tree, so level order equals array order and `nodes[0]` is the root. The `left` and `right` links stay intact.

### Interpretation note

The handout does not say what the returned `List<Node>` should contain. I chose "the heap's nodes in level order, with links intact", so it works as both a list and a tree. If a different interpretation is expected, only `_level_order` needs to change.

### A shortcut worth knowing

An in-order traversal of a BST is sorted ascending. A sorted ascending array is already a valid min-heap, and the reversed array is a valid max-heap. So the heapify step is not strictly needed for this task. I kept `HeapBuilder` because it reuses Task 1 and works for any input. Both approaches are O(n) after the traversal.

### Complexity

- `in_order`: O(n) time. Recursion depth equals the BST height, which is O(n) in the worst case (a skewed tree).
- Heap build: O(n). Level-order traversal: O(n).
- Total: **O(n)** after the BST exists.

## Testing

`tests/helpers.py` has small checkers:

- `is_heap(root, is_min)` checks that every parent satisfies the order property.
- `is_complete(root)` checks the shape with a BFS that must not see a gap before the end.
- `values_of(root)` collects the values, so we can confirm no value was lost or duplicated.

| Test | Checks |
|------|--------|
| min-heap and max-heap | heap order, completeness, same values as input, for empty, single, duplicates, sorted, reverse-sorted and negative inputs |
| root is extreme | min-heap root is the smallest value, max-heap root is the largest |
| input not mutated | the caller's list is unchanged after building |
| empty input | returns `None` (Task 1) or `[]` (Task 2) |
| BST in-order | output is sorted, including duplicates |
| level-order links | `nodes[i].left` is `nodes[2i + 1]` and `nodes[i].right` is `nodes[2i + 2]` |
| BST not modified | the BST is unchanged after transforming it |
| skewed BST | a BST that is effectively a linked list still transforms correctly |

## Suggested demo flow

1. Show the project layout and the heap definition (shape plus order) with the index formulas.
2. Walk through the `[5, 3, 8, 1, 2]` trace above, then run `create_min_heap` live to confirm it.
3. Explain `_sift_down`, why heapify goes bottom-up, and why it is O(n).
4. Show that one function serves both min and max through the comparison argument.
5. Build a BST, then run `bst_to_min_heap` and `bst_to_max_heap` and print the level-order values.
6. Mention the interpretation note and the sorted-array shortcut.
7. Run `python3 -m unittest -v` and walk through the edge cases.

## Likely questions

- **Why is heapify O(n) and not O(n log n)?** About half the nodes are leaves and need no work. A quarter can move at most 1 level, an eighth at most 2, and so on. The sum converges to O(n).
- **Why start from the last parent?** Everything after it is a leaf, and leaves are already valid heaps.
- **Why is the tree stored as a list first?** Index arithmetic makes parent and child lookups O(1) and removes the need for pointers during the algorithm. Pointers are only added at the end, to meet the `Node` requirement.
- **What happens with duplicates?** `<=` and `>=` allow equal values, and the sift-down comparison is strict, so equal values never cause extra swaps.
- **What if the BST is skewed?** `in_order` still returns the sorted values and the result is the same. Only the BST's recursion depth is worse.

## Sources

- Goodrich, Tamassia, Goldwasser, *Data Structures and Algorithms in Python*, Chapter 9, section 9.3.6 (bottom-up heap construction).
