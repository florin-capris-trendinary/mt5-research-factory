"""Excerpt, shortened: no backtest starts without enough free memory.

A 30B language model and a real-tick backtest do not fit into memory together.
Before this guard, long overnight runs crashed. Now the job waits, the model
is unloaded and the queue continues by itself.
"""


class Worker:

    def _memory_ok_or_wait(self):
        try:
            physical, commit = memory_status_gb()
        except Exception:
            return True                                # measuring failed: do not block the queue

        if commit >= MIN_FREE_COMMIT_GB and physical >= MIN_FREE_PHYS_GB:
            return True

        self._report(f"Low memory ({physical:.1f} GB RAM free), waiting")
        unload_language_model()
        stop_orphaned_test_agents()
        gc.collect()

        # Keep waiting, but react to "Stop" at any time. No job is lost.
        deadline = time.time() + MEM_WAIT_SECONDS
        while time.time() < deadline and not self.stop_event.is_set():
            time.sleep(0.5)
        return False
