# Task Management Microservices
These microservices provide Keyword Search and Active Status calculation for task management applications. They communicate using ZeroMQ (JSON payloads).

## 1. Keyword Search Microservice (`ms_search.py`)
Filters a list of tasks based on a keyword found in the title or description (case-insensitive).
* **Communication:** ZeroMQ (REQ/REP)
* **Port:** `tcp://localhost:5555`

**Request Format (JSON):**
```json
{
  "keyword": "urgent",
  "tasks": [
    {"title": "Do homework", "description": "urgent math assignment"},
    {"title": "Buy milk", "description": "regular milk"}
  ]
}
