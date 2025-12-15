"""
Ticketing System Queue

Simulates a service center ticketing system using a queue.

Time Complexity: O(1) for enqueue/dequeue operations
Space Complexity: O(n) where n is number of tickets in queue
"""

import time
import random
from datetime import datetime
from collections import deque
from typing import Optional


class Ticket:
    """Represents a customer ticket."""
    
    def __init__(self, ticket_number: int):
        self.ticket_number = ticket_number
        self.timestamp = datetime.now()
    
    def __repr__(self):
        return f"Ticket #{self.ticket_number} - {self.timestamp.strftime('%H:%M:%S')}"


class TicketQueue:
    """Queue-based ticketing system for service center."""
    
    def __init__(self):
        self._queue = deque()
        self._next_ticket_number = 1
    
    def generate_ticket(self) -> Ticket:
        """Generate and enqueue a new ticket. O(1)"""
        ticket = Ticket(self._next_ticket_number)
        self._queue.append(ticket)
        self._next_ticket_number += 1
        return ticket
    
    def serve_next(self) -> Optional[Ticket]:
        """Dequeue and return next ticket to serve. O(1)"""
        if self.is_empty():
            return None
        return self._queue.popleft()
    
    def peek(self) -> Optional[Ticket]:
        """View next ticket without removing. O(1)"""
        if self.is_empty():
            return None
        return self._queue[0]
    
    def is_empty(self) -> bool:
        """Check if queue is empty. O(1)"""
        return len(self._queue) == 0
    
    def size(self) -> int:
        """Return number of tickets in queue. O(1)"""
        return len(self._queue)
    
    def get_all_tickets(self) -> list:
        """Return list of all tickets (for testing)."""
        return list(self._queue)


def simulate_ticketing_system(num_customers: int = 5, real_time: bool = False):
    """
    Simulate ticketing system with generation and processing phases.
    
    Args:
        num_customers: Number of tickets to generate
        real_time: If True, adds random delays for realism
    """
    queue = TicketQueue()
    
    # Phase 1: Generate Tickets
    print("=" * 40)
    print("PHASE 1: GENERATING TICKETS")
    print("=" * 40)
    
    for i in range(num_customers):
        if real_time:
            time.sleep(random.uniform(0.1, 0.5))  # Random arrival interval
        ticket = queue.generate_ticket()
        print(f"Customer arrived: {ticket}")
    
    print(f"\nTotal tickets in queue: {queue.size()}")
    
    # Phase 2: Process Tickets
    print("\n" + "=" * 40)
    print("PHASE 2: SERVING CUSTOMERS")
    print("=" * 40)
    
    while not queue.is_empty():
        ticket = queue.serve_next()
        print(f"Now serving: {ticket}")
        if real_time:
            time.sleep(random.uniform(0.2, 0.8))  # Variable serving time
    
    print("\nAll customers served!")


if __name__ == "__main__":
    simulate_ticketing_system(num_customers=5, real_time=False)