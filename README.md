# Ticketing System Queue

Queue-based service center ticketing system simulation.

## Components

- **Ticket**: Stores ticket number and timestamp
- **TicketQueue**: Manages queue with generate/serve operations

## Complexity

| Operation | Time | Space |
|-----------|------|-------|
| generate_ticket | O(1) | O(1) |
| serve_next | O(1) | O(1) |
| peek | O(1) | O(1) |
| Overall | O(n) | O(n) |

## Files

- `ticketing_system.py` - Main implementation
- `test_ticketing_system.py` - Unit tests (5 normal + 5 edge cases)
- `diagram.mermaid` - System flowchart
- `clarifying_questions.md` - Interview questions

## Usage

```python
from ticketing_system import TicketQueue

queue = TicketQueue()
ticket = queue.generate_ticket()  # Customer takes number
served = queue.serve_next()       # Serve next customer
```

## Run Simulation

```bash
python ticketing_system.py
```

## Run Tests

```bash
python test_ticketing_system.py
```