# Task Scheduler Using a Max-Heap

A simple priority-based task scheduler. Each task has a name and a numeric priority; a higher number means higher priority.

## Run
Requires Python 3. In this folder, run:
```bash
python main.py
```

## Menu
1. Insert a task (INSERT).
2. Run the highest-priority task (EXTRACT-MAX).
3. Display pending tasks.
4. Exit.

## Complexity
- INSERT: O(log n)
- EXTRACT-MAX: O(log n)
- Read highest priority: O(1)
- Display all tasks: O(n)

## Files
- `main.py`: max-heap and interactive scheduler.
- `test_task_scheduler.py`: automated tests.
- `test_results.txt`: test output.
- `task_scheduler_report.pdf`: project report.
- `demo_script.md`: five-minute demo plan.
