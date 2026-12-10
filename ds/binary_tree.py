"""
Module: ds/binary_tree.py
Concept: Binary Tree for Event Hierarchy & Traversal Algorithms (CLO2)

A Binary Tree is a hierarchical non-linear data structure where each node has
at most two children, referred to as the 'left child' and the 'right child'.

In this Event & Wedding Management System:
- The Root represents the overall Wedding Celebration.
- Level 1 represents two primary streams:
    Left: Solemn / Sacred Ceremony
    Right: Celebratory / Social Reception
- Level 2+ represents specialized sub-events (e.g., Mehendi, Vows, Cocktail Gala, Banquet).

Traversal Algorithms Implemented:
1. Preorder Traversal (Root -> Left -> Right):
   Useful for cloning, serializing, or printing hierarchy top-down.
2. Inorder Traversal (Left -> Root -> Right):
   Visits left sub-events, then root event, then right sub-events.
3. Postorder Traversal (Left -> Right -> Root):
   Useful for bottom-up execution (e.g., wrap-up sub-events before closing main ceremony).

Time Complexities:
- Preorder / Inorder / Postorder Traversals: O(n) where n is the number of nodes.
- Search / Node Insertion: O(n) in a general binary tree.
- Tree Height / Node Counting: O(n).
Space Complexity: O(h) where h is tree height (call stack during recursion).
"""

class TreeNode:
    """
    Represents an event milestone or sub-event in the binary tree hierarchy.
    """
    def __init__(self, name, details=""):
        self.name = name.strip()
        self.details = details.strip()
        self.left = None    # Pointer to left child TreeNode
        self.right = None   # Pointer to right child TreeNode

    def is_leaf(self):
        return self.left is None and self.right is None

    def __repr__(self):
        return f"TreeNode('{self.name}')"


class BinaryTree:
    """
    Custom Binary Tree implementation built from scratch using classes.
    Organizes wedding events hierarchically and supports tree traversals.
    """
    def __init__(self, root_name="Grand Wedding Celebration", root_details="Master Wedding Event"):
        self.root = TreeNode(root_name, root_details)

    def find_node(self, target_name, current_node=None):
        """
        Recursively search for a node by its name (case-insensitive).
        Time Complexity: O(n)
        """
        if current_node is None:
            current_node = self.root

        if current_node is None:
            return None

        if current_node.name.lower() == target_name.strip().lower():
            return current_node

        # Search left subtree
        if current_node.left:
            found = self.find_node(target_name, current_node.left)
            if found:
                return found

        # Search right subtree
        if current_node.right:
            found = self.find_node(target_name, current_node.right)
            if found:
                return found

        return None

    def add_child(self, parent_name, child_name, side='left', details=""):
        """
        Attach a child node to a designated parent node on the left or right branch.
        Time Complexity: O(n) to locate parent node.
        
        :param parent_name: Name of existing parent event
        :param child_name: Name of new sub-event
        :param side: 'left' or 'right'
        :param details: Description/timing of event
        :return: (bool, message)
        """
        parent = self.find_node(parent_name)
        if not parent:
            return False, f"Parent event '{parent_name}' does not exist in the hierarchy."

        # Check for duplicate node name in entire tree
        if self.find_node(child_name) is not None:
            return False, f"An event named '{child_name}' already exists in the tree."

        side = side.lower().strip()
        new_node = TreeNode(child_name, details)

        if side == 'left':
            if parent.left is not None:
                return False, f"Parent '{parent.name}' already has a Left child ('{parent.left.name}'). Choose Right or a different parent."
            parent.left = new_node
            return True, f"Successfully added '{child_name}' as LEFT child of '{parent.name}'."
        elif side == 'right':
            if parent.right is not None:
                return False, f"Parent '{parent.name}' already has a RIGHT child ('{parent.right.name}'). Choose Left or a different parent."
            parent.right = new_node
            return True, f"Successfully added '{child_name}' as RIGHT child of '{parent.name}'."
        else:
            return False, f"Invalid side '{side}'. Specify 'left' or 'right'."

    def preorder_traversal(self, node=None, is_root=True):
        """
        Preorder Traversal: Root -> Left -> Right
        Time Complexity: O(n)
        """
        if is_root and node is None:
            node = self.root

        if node is None:
            return []

        result = [{'name': node.name, 'details': node.details}]
        result.extend(self.preorder_traversal(node.left, False))
        result.extend(self.preorder_traversal(node.right, False))
        return result

    def inorder_traversal(self, node=None, is_root=True):
        """
        Inorder Traversal: Left -> Root -> Right
        Time Complexity: O(n)
        """
        if is_root and node is None:
            node = self.root

        if node is None:
            return []

        result = []
        result.extend(self.inorder_traversal(node.left, False))
        result.append({'name': node.name, 'details': node.details})
        result.extend(self.inorder_traversal(node.right, False))
        return result

    def postorder_traversal(self, node=None, is_root=True):
        """
        Postorder Traversal: Left -> Right -> Root
        Time Complexity: O(n)
        """
        if is_root and node is None:
            node = self.root

        if node is None:
            return []

        result = []
        result.extend(self.postorder_traversal(node.left, False))
        result.extend(self.postorder_traversal(node.right, False))
        result.append({'name': node.name, 'details': node.details})
        return result

    def get_all_node_names(self, node=None, is_root=True):
        """Return list of all existing node names for populating dropdown options."""
        if is_root and node is None:
            node = self.root

        if node is None:
            return []

        names = [node.name]
        if node.left:
            names.extend(self.get_all_node_names(node.left, False))
        if node.right:
            names.extend(self.get_all_node_names(node.right, False))
        return names

    def count_nodes(self, node=None, is_root=True):
        """Return total number of nodes in tree. Time Complexity: O(n)."""
        if is_root and node is None:
            node = self.root
        if node is None:
            return 0
        return 1 + self.count_nodes(node.left, False) + self.count_nodes(node.right, False)

    def get_height(self, node=None, is_root=True):
        """Return height of tree (maximum depth). Time Complexity: O(n)."""
        if is_root and node is None:
            node = self.root
        if node is None:
            return 0
        left_h = self.get_height(node.left, False)
        right_h = self.get_height(node.right, False)
        return 1 + max(left_h, right_h)

    def to_dict(self, node=None, is_root=True):
        """
        Convert tree into a nested dictionary structure for CSS visualization in HTML.
        """
        if is_root and node is None:
            node = self.root

        if node is None:
            return None

        return {
            'name': node.name,
            'details': node.details,
            'has_children': (node.left is not None or node.right is not None),
            'left': self.to_dict(node.left, False) if node.left else None,
            'right': self.to_dict(node.right, False) if node.right else None
        }

    def reset_default_tree(self):
        """Build standard wedding hierarchy with ceremonies and receptions."""
        self.root = TreeNode("Wedding Gala", "Comprehensive Wedding Event Master")
        
        # Level 1
        self.root.left = TreeNode("Sacred Ceremony", "Traditional Rituals & Vows")
        self.root.right = TreeNode("Grand Reception", "Evening Dinner & Celebration")

        # Level 2 (Ceremony sub-events)
        self.root.left.left = TreeNode("Haldi & Mehendi", "Pre-wedding vibrant festivities")
        self.root.left.right = TreeNode("Vows & Ring Exchange", "Main sacred marriage rites")

        # Level 2 (Reception sub-events)
        self.root.right.left = TreeNode("Cocktail Welcome", "Appetizers & Toasting")
        self.root.right.right = TreeNode("Banquet & Dance", "Royal feast and celebration")
