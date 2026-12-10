"""
Module: ds/bst.py
Concept: Binary Search Tree (BST) for Event & Booking Storage (CLO2)

A Binary Search Tree is a binary tree with the BST invariant property:
- For every node N with key K:
  - All keys in the Left Subtree of N are strictly less than K (left.key < K).
  - All keys in the Right Subtree of N are strictly greater than K (right.key > K).

Why BST for Event Storage?
- Average Search Time: O(log n) compared to O(n) in an unsorted list or linked list.
- Inorder Traversal automatically produces sorted output in O(n) time without extra sorting.
- Efficient dynamic additions and deletions.

Features:
- Insert new booking key & metadata
- Search with exact Path Traversal Log and Comparison Count
- Delete (handling 0, 1, and 2 children via inorder successor)
- Inorder, Preorder, Postorder traversals

Time Complexities:
- Search: Average O(log n), Worst Case O(n) (unbalanced tree)
- Insert: Average O(log n), Worst Case O(n)
- Delete: Average O(log n), Worst Case O(n)
- Inorder Traversal: O(n)
Space Complexity: O(h) where h is the tree height.
"""

class BSTNode:
    """
    Represents an event booking record stored in the Binary Search Tree.
    """
    def __init__(self, key, event_name, client_name, event_date, budget, venue):
        self.key = int(key)  # Unique numeric Booking ID (search key)
        self.event_name = event_name.strip()
        self.client_name = client_name.strip()
        self.event_date = str(event_date).strip()
        self.budget = float(budget)
        self.venue = venue.strip()
        self.left = None     # BSTNode pointer
        self.right = None    # BSTNode pointer

    def to_dict(self):
        return {
            'key': self.key,
            'event_name': self.event_name,
            'client_name': self.client_name,
            'event_date': self.event_date,
            'budget': f"₹{self.budget:,.2f}",
            'venue': self.venue
        }

    def __repr__(self):
        return f"BSTNode(ID={self.key}, '{self.event_name}')"


class BinarySearchTree:
    """
    Custom Binary Search Tree implementation built from scratch using classes.
    """
    def __init__(self):
        self.root = None
        self._count = 0

    def is_empty(self):
        return self.root is None

    def size(self):
        return self._count

    def insert(self, key, event_name, client_name, event_date, budget, venue):
        """
        Insert a new booking record into the BST maintaining the BST invariant.
        Time Complexity: Average O(log n), Worst O(n).
        :return: (bool, message)
        """
        key = int(key)
        if self.root is None:
            self.root = BSTNode(key, event_name, client_name, event_date, budget, venue)
            self._count += 1
            return True, f"Created root booking with ID #{key}."

        current = self.root
        while True:
            if key == current.key:
                return False, f"Booking ID #{key} already exists in BST! IDs must be unique."
            elif key < current.key:
                if current.left is None:
                    current.left = BSTNode(key, event_name, client_name, event_date, budget, venue)
                    self._count += 1
                    return True, f"Inserted Booking ID #{key} into Left Subtree of #{current.key}."
                current = current.left
            else:
                if current.right is None:
                    current.right = BSTNode(key, event_name, client_name, event_date, budget, venue)
                    self._count += 1
                    return True, f"Inserted Booking ID #{key} into Right Subtree of #{current.key}."
                current = current.right

    def search(self, key):
        """
        Search for a booking by ID.
        Tracks the complete decision path and the exact number of key comparisons made.
        Time Complexity: Average O(log n), Worst O(n).
        
        :param key: Integer booking ID to find
        :return: (found_record_dict, path_list, step_logs, comparisons_count)
        """
        key = int(key)
        path = []
        step_logs = []
        comparisons = 0

        current = self.root
        while current is not None:
            comparisons += 1
            path.append(current.key)

            if key == current.key:
                step_logs.append({
                    'step': comparisons,
                    'current_node': current.key,
                    'action': f"Match Found! Target ID {key} equals Node {current.key}.",
                    'decision': "Found & Terminated"
                })
                return current.to_dict(), path, step_logs, comparisons

            elif key < current.key:
                step_logs.append({
                    'step': comparisons,
                    'current_node': current.key,
                    'action': f"Target {key} < Node {current.key}. Diverting to LEFT child.",
                    'decision': "Branch Left"
                })
                current = current.left
            else:
                step_logs.append({
                    'step': comparisons,
                    'current_node': current.key,
                    'action': f"Target {key} > Node {current.key}. Diverting to RIGHT child.",
                    'decision': "Branch Right"
                })
                current = current.right

        # If we reached None without finding key
        step_logs.append({
            'step': comparisons + 1,
            'current_node': "None (Leaf reached)",
            'action': f"Reached empty pointer. Booking ID #{key} does NOT exist in the tree.",
            'decision': "Not Found"
        })
        return None, path, step_logs, comparisons

    def min_value_node(self, node):
        """
        Find the node with the minimum key in the subtree rooted at node
        (the leftmost descendant).
        """
        current = node
        while current.left is not None:
            current = current.left
        return current

    def delete(self, key):
        """
        Delete a booking by ID from the BST.
        Time Complexity: Average O(log n), Worst O(n).
        :return: (bool, message)
        """
        key = int(key)
        deleted = [False]
        deleted_name = [""]

        def _delete_node(root, target_key):
            if root is None:
                return root

            if target_key < root.key:
                root.left = _delete_node(root.left, target_key)
            elif target_key > root.key:
                root.right = _delete_node(root.right, target_key)
            else:
                # Node with matching key found!
                deleted[0] = True
                deleted_name[0] = root.event_name

                # Case 1 & 2: Node has 0 or 1 child
                if root.left is None:
                    temp = root.right
                    root = None
                    return temp
                elif root.right is None:
                    temp = root.left
                    root = None
                    return temp

                # Case 3: Node with 2 children
                # Get the inorder successor (smallest in the right subtree)
                successor = self.min_value_node(root.right)
                
                # Copy successor data into this node
                root.key = successor.key
                root.event_name = successor.event_name
                root.client_name = successor.client_name
                root.event_date = successor.event_date
                root.budget = successor.budget
                root.venue = successor.venue

                # Delete the successor from right subtree
                root.right = _delete_node(root.right, successor.key)

            return root

        self.root = _delete_node(self.root, key)
        if deleted[0]:
            self._count -= 1
            return True, f"Successfully deleted Booking #{key} ('{deleted_name[0]}') from BST."
        return False, f"Booking ID #{key} was not found in the BST."

    def to_tree_dict(self, node=None, is_root=True):
        """Nested dict of the tree shape. Used only by the animated visualizer."""
        if is_root and node is None:
            node = self.root
        if node is None:
            return None
        return {
            'key': node.key,
            'event_name': node.event_name,
            'client_name': node.client_name,
            'left': self.to_tree_dict(node.left, False) if node.left else None,
            'right': self.to_tree_dict(node.right, False) if node.right else None
        }

    def inorder(self, node=None, is_root=True):
        """
        Inorder Traversal: Left -> Root -> Right.
        Returns records sorted in ascending order of Booking ID.
        Time Complexity: O(n).
        """
        if is_root and node is None:
            node = self.root

        if node is None:
            return []

        result = []
        result.extend(self.inorder(node.left, False))
        result.append(node.to_dict())
        result.extend(self.inorder(node.right, False))
        return result

    def preorder(self, node=None, is_root=True):
        """Preorder Traversal: Root -> Left -> Right."""
        if is_root and node is None:
            node = self.root
        if node is None:
            return []
        result = [node.to_dict()]
        result.extend(self.preorder(node.left, False))
        result.extend(self.preorder(node.right, False))
        return result

    def postorder(self, node=None, is_root=True):
        """Postorder Traversal: Left -> Right -> Root."""
        if is_root and node is None:
            node = self.root
        if node is None:
            return []
        result = []
        result.extend(self.postorder(node.left, False))
        result.extend(self.postorder(node.right, False))
        result.append(node.to_dict())
        return result
