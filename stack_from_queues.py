"""
Stack implemented using two queues.

This module assumes a Queue class with: enqueue(int), dequeue()->int, front()->int, is_empty()->bool, clear()->None.
"""

from __future__ import annotations
from queue import Queue

class StackFromQueues:
    """
    A LIFO stack implemented using two FIFO queues.
    
    At any time, **exactly one** of q1 or q2 holds all the elements; the other is empty.
    Push appends to the non-empty queue.
    Top/Pop shift elements to expose/remove the most-recently-pushed value.
    """

    def __init__(self) -> None:
        # initialize/create the stack from queues
        self.q1 = Queue()
        self.q2 = Queue()

    def is_empty(self) -> bool:
        """
        Empty and returns True iff both queues are empty.
        """

        return (self.q1.is_empty() and self.q2.is_empty())


    def push(self, value: int) -> None:
        """
        Enqueue into whichever queue is currently non-empty.
        """
        if self.q1.is_empty():
            self.q2.enqueue(value)
        elif self.q2.is_empty():
            self.q1.enqueue(value)
        else:
            raise AssertionError

    def _active_and_passive(self):
        """
        Helper: return (start, final) 
        'start' is the currently non-empty queue; 'final' is the empty queue.
        """

        if self.q1.is_empty():
            return (self.q2, self.q1)
        elif self.q2.is_empty():
            return (self.q1, self.q2)
        else:
            raise AssertionError

    def top(self) -> int:
        """
        Return the top value *without removing* it.

        Raises:
            AssertionError if the stack is empty.
        """
        # the top of the stack is the newest element
        # the front of the queue is the oldest element
        (active_queue, passive_queue) = self._active_and_passive()
        the_top = active_queue.front() # this should automatically continue
        #           to throw the assertion error that .front() raises

        while not active_queue.is_empty():
            the_top = active_queue.front()
            passive_queue.enqueue(active_queue.dequeue())
        # once active queue has put all of its elements into passive queue
        # the front of passive_queue will be the newest added element
        # I sure do wish I could use .last of queues

        # Now we reverse the list again, so that the front of active queue 
        # is always the oldest element. We remember the top tho
        while not passive_queue.is_empty():
            passive_queue.enqueue(active_queue.dequeue())

        return the_top

    def pop(self) -> int:
        """
        Remove and return the top value.

        Raises:
            AssertionError if the stack is empty.
        """

        # quite similar to .top()
        (active_queue, passive_queue) = self._active_and_passive()
        the_top = active_queue.front() # this should automatically continue
        #           to throw the assertion error that .front() raises

        while not active_queue.is_empty():
            the_top = active_queue.front()
            passive_queue.enqueue(active_queue.dequeue())
        # once active queue has put all of its elements into passive queue
        # the front of passive_queue will be the newest added element
        # I sure do wish I could use .last of queues

        # now we dequeue the front of passive_queue, which is the newest element
        passive_queue.dequeue()

        # Now we reverse the list again, so that the front of active queue 
        # is always the oldest element. We remember the top tho
        while not passive_queue.is_empty():
            passive_queue.enqueue(active_queue.dequeue())

        return the_top
        

    def clear(self) -> None:
        """
        Python's GC handles memory; we call clear() to break links and empty both queues.
        """
        self.q1.clear()
        self.q2.clear()

    
