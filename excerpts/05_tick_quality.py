"""Excerpt, shortened: how good was the tick data behind this result?

The tester log states how many ticks and bars were processed. The ratio shows
whether real ticks were used or only interpolated bars. Runs on weak data are
marked, so they do not end up next to good ones in the ranking.
"""

RE_TICKS_BARS = re.compile(r"(\S+),(\S+):\s*(\d+)\s*ticks,\s*(\d+)\s*bars\s*generated", re.I)


def ticks_per_bar(log_text):
    matches = RE_TICKS_BARS.findall(log_text)
    if not matches:
        return None                                    # unknown stays unknown, no guess
    _symbol, _period, ticks, bars = matches[-1]
    return int(ticks) / max(1, int(bars))
