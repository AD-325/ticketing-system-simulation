# Clarifying Questions

## 1. Ticket Numbering
**Q:** Should ticket numbers reset daily or be globally unique?  
**Assumption:** Sequential per session, starting from 1.

## 2. Timestamp Precision
**Q:** What precision for timestamps (seconds, milliseconds)?  
**Assumption:** Seconds precision is sufficient.

## 3. Priority Handling
**Q:** Are all tickets equal priority or support VIP?  
**Assumption:** FIFO only, no priority queue.

## 4. Persistence
**Q:** Should tickets persist across system restarts?  
**Assumption:** In-memory only, no persistence.

## 5. Concurrent Access
**Q:** Multiple servers generating/serving tickets?  
**Assumption:** Single-threaded operation.

## 6. Queue Capacity
**Q:** Is there a maximum queue size?  
**Assumption:** No limit, queue grows as needed.