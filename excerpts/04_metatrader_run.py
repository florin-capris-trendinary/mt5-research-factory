"""Excerpt, shortened: start MetaTrader 5, wait for the result, close it again.

The test itself runs in the MetaTrader 5 Strategy Tester. Python only controls
it. A run counts as done when the tester has written its own metrics file,
not when the process has ended.
"""


def run_backtest(request):
    config = write_tester_config(request)              # symbol, period, dates, real-tick model
    result = BacktestResult(request.run_id)

    # Terminals the user has opened are reported and never touched.
    report_foreign_terminals(existing_mt5_pids())

    process = start_terminal(config)
    limit_cpu(process)                                 # the PC stays usable during long runs
    deadline = time.time() + BACKTEST_TIMEOUT_SEC

    while True:
        time.sleep(POLL_INTERVAL)

        if metrics_file_ready(request.run_id):
            wait_for_self_shutdown(process)
            result.status = "ok"
            break
        if process.poll() is not None:
            result.status = "no_report"                # terminal closed without a result
            break
        if time.time() > deadline:
            terminate(process)
            result.status = "timeout"
            break

    # ... fallbacks for late or relocated reports are left out here
    return result
