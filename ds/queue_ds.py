"""
Module: ds/queue_ds.py
Concept: Linked-List-Based FIFO Queue for RSVP & Booking Requests (CLO1)

A Queue is a linear First-In, First-Out (FIFO) data structure.
The first element added to the queue will be the first one to be removed.
Here, we implement the Queue strictly from scratch using singly-linked nodes
with both 'front' and 'rear' pointers, ensuring constant time O(1) for both
enqueue and dequeue operations without using Python lists or collections.deque.

Time Complexities:
- Enqueue: O(1) - Constant time addition at the rear pointer
- Dequeue: O(1) - Constant time removal from the front pointer
- Peek: O(1) - Constant time inspection of the front element
- Is_Empty / Size: O(1)
- Traversal / to_list: O(n) - Linear time to inspect all pending bookings
Space Complexity: O(n) where n is the number of queued bookings.
"""

class QueueNode:
    """
    Represents an individual node in the linked-list-based Queue.
    Stores booking request data and a pointer to the next queued node.
    """
    def __init__(self, data):
        """
        Initialize QueueNode.
        :param data: Dictionary containing:
                     'request_id': Unique request identifier (e.g., 'REQ-1001')
                     'client_name': Name of couple or organizer
                     'event_type': 'Wedding Ceremony', 'Reception', 'Engagement', 'Haldi/Mehendi', etc.
                     'event_date': Planned date of the event (string YYYY-MM-DD)
                     'guest_count': Estimated number of attendees (int)
                     'special_request': Notes or special requests
                     'submitted_at': Timestamp string
        """
        self.data = dict(data)
        self.next = None

    def __repr__(self):
        return f"QueueNode({self.data.get('request_id')} - {self.data.get('client_name')})"


class BookingQueue:
    """
    Custom First-In First-Out (FIFO) Queue implemented using a Linked List.
    Used for processing RSVP and wedding booking requests in strict arrival order.
    """
    def __init__(self):
        """Initialize an empty Queue with front and rear pointers set to None."""
        self.front = None
        self.rear = None
        self._count = 0

    def is_empty(self):
        """
        Check if the queue has no pending items.
        Time Complexity: O(1)
        """
        return self.front is None

    def size(self):
        """
        Return the total number of items currently waiting in the queue.
        Time Complexity: O(1)
        """
        return self._count

    def enqueue(self, data):
        """
        Add a new booking request to the back (rear) of the queue.
        Time Complexity: O(1)
        :param data: Booking request dictionary
        """
        new_node = QueueNode(data)
        if self.is_empty():
            # When queue is empty, new node is both front and rear
            self.front = new_node
            self.rear = new_node
        else:
            # Link current rear to new node and advance rear pointer
            self.rear.next = new_node
            self.rear = new_node

        self._count += 1
        return True

    def dequeue(self):
        """
        Remove and return the oldest booking request from the front of the queue.
        Time Complexity: O(1)
        :return: (booking_data, error_message)
        """
        if self.is_empty():
            return None, "Queue is empty. No pending booking requests to process."

        removed_data = self.front.data
        self.front = self.front.next

        # If front becomes None, queue is now empty, so reset rear as well
        if self.front is None:
            self.rear = None

        self._count -= 1
        return removed_data, None

    def peek(self):
        """
        Inspect the front booking request without removing it.
        Time Complexity: O(1)
        :return: booking_data or None
        """
        if self.is_empty():
            return None
        return dict(self.front.data)

    def to_list(self):
        """
        Traverse the queue from front to rear and return an ordered list
        of all pending requests for display in the template.
        Time Complexity: O(n)
        """
        items = []
        current = self.front
        order = 1
        while current is not None:
            item = dict(current.data)
            item['queue_position'] = order
            items.append(item)
            current = current.next
            order += 1
        return items

    def clear(self):
        """Reset the queue to empty. Time Complexity: O(1)."""
        self.front = None
        self.rear = None
        self._count = 0
