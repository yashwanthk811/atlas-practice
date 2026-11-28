# Atlas task selection

By default, select_tasks shows unfinished tasks only (done is False), in their original order.

Completed tasks are hidden from this view, not deleted. The stored records are never changed.

To see every task, including completed ones, call select_tasks(tasks, "all"). Original order is kept in that view too.

Any other mode raises ValueError.
