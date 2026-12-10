"""
Module: ds/stack_ds.py
Concept: List-Based LIFO Stack for Action History & Undo Functionality (CLO1)

A Stack is a linear Last-In, First-Out (LIFO) data structure.
The last item pushed onto the stack is the very first one to be popped off.
Per the project guidelines, this stack is implemented using a Python list as the
underlying storage container, encapsulated strictly within a custom Stack class.

Every state-modifying action (such as adding/deleting a guest or booking) pushes
an action record onto this stack. When the user clicks 'Undo Last Action', the
most recent action is popped from the top of the stack and reverted.

Time Complexities:
- Push: O(1) amortized
- Pop: O(1)
- Peek: O(1)
- Is_Empty / Size: O(1)
- Display / to_list: O(n)
Space Complexity: O(n) where n is the number of stored actions.
"""

from datetime import datetime


class ActionStack:
    """
    Custom LIFO Stack class backed by a Python list.
    Tracks user operations across the application to support seamless Undo actions.
    """
    def __init__(self):
        """Initialize an empty list-based stack."""
        self._items = []

    def is_empty(self):
        """Check if stack is empty. Time Complexity: O(1)."""
        return len(self._items) == 0

    def size(self):
        """Return the number of actions currently in the stack. Time Complexity: O(1)."""
        return len(self._items)

    def push(self, action_type, entity, payload, description=""):
        """
        Push a new action onto the top of the stack.
        Time Complexity: O(1) amortized.
        
        :param action_type: String code ('ADD_GUEST', 'DELETE_GUEST', 'UPDATE_GUEST',
                                         'ENQUEUE_BOOKING', 'DEQUEUE_BOOKING')
        :param entity: Domain entity affected ('guest', 'booking', etc.)
        :param payload: Snapshot data required to reverse the action
        :param description: Human-friendly explanation shown on UI
        """
        action_record = {
            'action_type': action_type,
            'entity': entity,
            'payload': payload,
            'description': description,
            'timestamp': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self._items.append(action_record)
        return True

    def pop(self):
        """
        Pop and return the most recently pushed action from the top of the stack.
        Time Complexity: O(1).
        :return: (action_record, error_message)
        """
        if self.is_empty():
            return None, "Undo stack is empty. No recent actions to undo."
        return self._items.pop(), None

    def peek(self):
        """
        Inspect the top action on the stack without popping it.
        Time Complexity: O(1).
        """
        if self.is_empty():
            return None
        return dict(self._items[-1])

    def to_list(self):
        """
        Return all actions ordered from TOP of stack to BOTTOM of stack
        for realistic visual stack inspection in templates.
        Time Complexity: O(n).
        """
        result = []
        total = len(self._items)
        for i in range(total - 1, -1, -1):
            item = dict(self._items[i])
            item['stack_level'] = i + 1
            item['is_top'] = (i == total - 1)
            result.append(item)
        return result

    def clear(self):
        """Reset the stack. Time Complexity: O(1)."""
        self._items = []
