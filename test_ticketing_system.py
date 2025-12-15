"""
Unit Tests for Ticketing System
"""

import unittest
from datetime import datetime
from ticketing_system import Ticket, TicketQueue


class TestTicket(unittest.TestCase):
    """Test suite for Ticket class."""
    
    def test_ticket_creation(self):
        """Ticket stores number and timestamp."""
        ticket = Ticket(1)
        self.assertEqual(ticket.ticket_number, 1)
        self.assertIsInstance(ticket.timestamp, datetime)


class TestTicketQueue(unittest.TestCase):
    """Test suite for TicketQueue class."""
    
    # ==================== NORMAL CASES ====================
    
    def test_normal_generate_single_ticket(self):
        """Generate one ticket and verify queue state."""
        queue = TicketQueue()
        ticket = queue.generate_ticket()
        self.assertEqual(ticket.ticket_number, 1)
        self.assertEqual(queue.size(), 1)
    
    def test_normal_generate_multiple_tickets(self):
        """Generate multiple tickets with sequential numbers."""
        queue = TicketQueue()
        tickets = [queue.generate_ticket() for _ in range(3)]
        self.assertEqual([t.ticket_number for t in tickets], [1, 2, 3])
        self.assertEqual(queue.size(), 3)
    
    def test_normal_fifo_order(self):
        """Tickets served in FIFO order."""
        queue = TicketQueue()
        queue.generate_ticket()  # #1
        queue.generate_ticket()  # #2
        queue.generate_ticket()  # #3
        
        self.assertEqual(queue.serve_next().ticket_number, 1)
        self.assertEqual(queue.serve_next().ticket_number, 2)
        self.assertEqual(queue.serve_next().ticket_number, 3)
    
    def test_normal_peek_does_not_remove(self):
        """Peek returns next ticket without removing."""
        queue = TicketQueue()
        queue.generate_ticket()
        
        peeked = queue.peek()
        self.assertEqual(peeked.ticket_number, 1)
        self.assertEqual(queue.size(), 1)  # Still in queue
    
    def test_normal_mixed_operations(self):
        """Interleaved generate and serve operations."""
        queue = TicketQueue()
        queue.generate_ticket()  # #1
        queue.generate_ticket()  # #2
        queue.serve_next()       # Serve #1
        queue.generate_ticket()  # #3
        
        self.assertEqual(queue.size(), 2)
        self.assertEqual(queue.serve_next().ticket_number, 2)
    
    # ==================== EDGE CASES ====================
    
    def test_edge_empty_queue_serve(self):
        """Serve from empty queue returns None."""
        queue = TicketQueue()
        self.assertIsNone(queue.serve_next())
    
    def test_edge_empty_queue_peek(self):
        """Peek empty queue returns None."""
        queue = TicketQueue()
        self.assertIsNone(queue.peek())
    
    def test_edge_is_empty_check(self):
        """is_empty returns correct state."""
        queue = TicketQueue()
        self.assertTrue(queue.is_empty())
        queue.generate_ticket()
        self.assertFalse(queue.is_empty())
        queue.serve_next()
        self.assertTrue(queue.is_empty())
    
    def test_edge_serve_all_then_generate(self):
        """Generate after emptying queue continues numbering."""
        queue = TicketQueue()
        queue.generate_ticket()  # #1
        queue.serve_next()
        ticket = queue.generate_ticket()  # #2
        self.assertEqual(ticket.ticket_number, 2)
    
    def test_edge_large_queue(self):
        """Handle large number of tickets."""
        queue = TicketQueue()
        for _ in range(1000):
            queue.generate_ticket()
        self.assertEqual(queue.size(), 1000)
        self.assertEqual(queue.serve_next().ticket_number, 1)


def run_tests_with_verbosity(verbosity=2):
    """Run all tests with specified verbosity level."""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    suite.addTests(loader.loadTestsFromTestCase(TestTicket))
    suite.addTests(loader.loadTestsFromTestCase(TestTicketQueue))
    runner = unittest.TextTestRunner(verbosity=verbosity)
    runner.run(suite)


if __name__ == '__main__':
    run_tests_with_verbosity(verbosity=2)