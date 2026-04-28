from __future__ import annotations
from typing import Optional
from node import Node

def list_reverse(first: Optional[Node]) -> Optional[Node]:
    """Reverses a singly-linked list in place with explicit type hints."""
    next_node = None
    new_head = first
    if not first is None:
        while not first.next is None:
            next_node = first.next
            first.next = next_node.next
            next_node.next = new_head
            new_head = next_node

    return new_head