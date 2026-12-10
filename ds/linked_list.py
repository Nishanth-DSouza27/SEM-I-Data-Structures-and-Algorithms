"""
Module: ds/linked_list.py
Concept: Singly Linked List for Guest & Vendor Management (CLO1)

A Singly Linked List is a linear data structure where each element (Node) 
contains its data and a reference (pointer) to the next node in sequence.
Unlike arrays, elements are not stored at contiguous memory locations,
allowing efficient dynamic insertions and deletions without reallocation.

Time Complexities:
- Insert at Beginning: O(1)
- Insert at End: O(n) [or O(1) if tail pointer maintained; here O(n) standard traversal]
- Insert at Position: O(n)
- Delete by Name: O(n)
- Search by Name: O(n)
- Update by Name: O(n)
- Display / Traversal: O(n)
Space Complexity: O(n) where n is the number of nodes.
"""

class GuestNode:
    """
    Represents an individual node in the Guest LinkedList.
    Stores guest/vendor record and pointer to next node.
    """
    def __init__(self, data):
        """
        Initialize a GuestNode.
        :param data: Dictionary containing:
                     'name': Guest/Vendor full name (string)
                     'phone': Contact telephone number (string)
                     'category': 'VIP', 'Bride Family', 'Groom Family', 'Vendor', 'Friend'
                     'rsvp_status': 'Confirmed', 'Pending', 'Declined'
        """
        self.data = dict(data)  # Copy of dictionary record
        self.next = None        # Pointer to the next node (initially None)

    def __repr__(self):
        return f"GuestNode({self.data.get('name')}, next={'Node' if self.next else 'None'})"


class LinkedList:
    """
    Custom Singly Linked List implementation built from scratch using classes.
    Manages wedding guests and vendors dynamically in memory.
    """
    def __init__(self):
        """Initialize an empty Linked List."""
        self.head = None
        self._count = 0

    def is_empty(self):
        """Check if linked list contains no elements. Time Complexity: O(1)."""
        return self.head is None

    def size(self):
        """Return total number of nodes in the linked list. Time Complexity: O(1)."""
        return self._count

    def insert_at_beginning(self, data):
        """
        Insert a new guest at the head (beginning) of the list.
        Time Complexity: O(1) - Constant time since no traversal is required.
        """
        new_node = GuestNode(data)
        new_node.next = self.head
        self.head = new_node
        self._count += 1
        return True

    def insert_at_end(self, data):
        """
        Insert a new guest at the tail (end) of the list.
        Time Complexity: O(n) - Linear time because we traverse to the last node.
        """
        new_node = GuestNode(data)
        if self.is_empty():
            self.head = new_node
            self._count += 1
            return True

        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node
        self._count += 1
        return True

    def insert_at_position(self, data, position):
        """
        Insert a new guest at a specific 1-based position index.
        Position 1 is the beginning.
        Time Complexity: O(n) - Linear time to traverse to (position - 1).
        :param data: Guest record dictionary
        :param position: 1-indexed position integer
        :return: (bool, str) - Success flag and message
        """
        if position < 1 or position > self._count + 1:
            return False, f"Invalid position {position}. Valid range is 1 to {self._count + 1}."

        if position == 1:
            self.insert_at_beginning(data)
            return True, f"Inserted '{data['name']}' at position 1 (beginning)."

        new_node = GuestNode(data)
        current = self.head
        # Traverse to the node right before the target position
        for _ in range(1, position - 1):
            current = current.next

        new_node.next = current.next
        current.next = new_node
        self._count += 1
        return True, f"Inserted '{data['name']}' at position {position}."

    def delete_by_name(self, name):
        """
        Delete a guest record by matching name (case-insensitive).
        Time Complexity: O(n) - Traverses until target is found or list ends.
        :param name: Name of guest to remove
        :return: (deleted_data, error_message)
        """
        if self.is_empty():
            return None, "Guest list is empty. Nothing to delete."

        target = name.strip().lower()
        current = self.head
        previous = None

        while current is not None:
            if current.data.get('name', '').strip().lower() == target:
                deleted_data = current.data
                if previous is None:
                    # Deleting the head node
                    self.head = current.next
                else:
                    # Bypassing the current node
                    previous.next = current.next
                self._count -= 1
                return deleted_data, None
            previous = current
            current = current.next

        return None, f"Guest '{name}' was not found in the list."

    def search(self, name):
        """
        Search for a guest by name (case-insensitive).
        Time Complexity: O(n) - Traverses through nodes sequentially.
        :param name: Name to search
        :return: (dict, int) - (guest_data, position) if found, else (None, -1)
        """
        if self.is_empty():
            return None, -1

        target = name.strip().lower()
        current = self.head
        pos = 1

        while current is not None:
            if current.data.get('name', '').strip().lower() == target:
                return current.data, pos
            current = current.next
            pos += 1

        return None, -1

    def update(self, name, updated_fields):
        """
        Update an existing guest's details by name.
        Time Complexity: O(n) - Traverses to find the matching node.
        :param name: Name of guest to update
        :param updated_fields: Dictionary of fields to update
        :return: (bool, old_data, str)
        """
        if self.is_empty():
            return False, None, "Guest list is empty."

        target = name.strip().lower()
        current = self.head

        while current is not None:
            if current.data.get('name', '').strip().lower() == target:
                old_data = dict(current.data)
                for key, val in updated_fields.items():
                    if val is not None and val != "":
                        current.data[key] = val
                return True, old_data, f"Successfully updated records for '{current.data['name']}'."
            current = current.next

        return False, None, f"Guest '{name}' not found."

    def display(self):
        """
        Traverse the list and return all guest records as a Python list.
        Time Complexity: O(n) - Visits every node once.
        """
        records = []
        current = self.head
        index = 1
        while current is not None:
            record_copy = dict(current.data)
            record_copy['position'] = index
            records.append(record_copy)
            current = current.next
            index += 1
        return records

    def to_list(self):
        """Return list of pure data dictionaries without index metadata."""
        records = []
        current = self.head
        while current is not None:
            records.append(dict(current.data))
            current = current.next
        return records

    def clear(self):
        """Reset the linked list to empty state. Time Complexity: O(1)."""
        self.head = None
        self._count = 0
