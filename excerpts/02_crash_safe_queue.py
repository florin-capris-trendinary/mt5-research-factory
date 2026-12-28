"""Excerpt, shortened: a queue that survives a crash and never tests twice.

A unique index over strategy, symbol, timeframe and period blocks duplicates.
After a restart, interrupted jobs go back to 'pending'.
"""


def enqueue(jobs):
    with _lock, _connect() as con:
        for job in jobs:
            signature = spec_hash(job["spec"])
            if has_good_result(con, signature, job):
                continue                               # already tested, result is in the database
            try:
                insert_pending(con, signature, job)
            except sqlite3.IntegrityError:
                pass                                   # same job is already waiting


def reset_running_to_pending():
    """Called on start: whatever was 'running' was interrupted."""
    with _lock, _connect() as con:
        cur = con.execute(
            "UPDATE jobs SET status='pending', started_at=NULL WHERE status='running'"
        )
        return cur.rowcount
