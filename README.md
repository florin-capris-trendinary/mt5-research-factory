# MT5 Research Factory

**One click starts a queue that writes, tests and ranks trading strategies in MetaTrader 5 on its own.**

[Portfolio](https://trendinary.de/en/portfolio/)

![Dashboard: test batch with 536 of 536 jobs done](images/dashboard.jpg)

I start the program, fill the queue and press Start. The Research Factory then opens MetaTrader 5 by itself, loads strategy, settings and data, runs the backtest, saves the result and moves on to the next job.

- **24** strategy types
- **100,000+** variants as pipeline capacity, not as executed tests
- **536 of 536** jobs completed in a test batch

## How the parts work together

```mermaid
flowchart LR
    A[Local LLM via Ollama<br>or parameter sweep] --> B[Schema check]
    B --> C[Queue<br>SQLite]
    C --> D[MQL5 code<br>and compiler]
    D --> E[MetaTrader 5<br>Strategy Tester]
    T[(Tick data<br>broker or Dukascopy)] --> E
    E --> F[Metrics<br>and ranking]
    F --> G[Walk-forward<br>stage 2]
    G --> C
```

| Part | Job |
|---|---|
| **Python** | Controls everything: queue, code generation, start and monitoring of MetaTrader 5, evaluation |
| **Ollama, local LLM** | Suggests strategy variants. Runs on my own PC, so there are no token costs |
| **MetaTrader 5** | Runs the actual backtest in its Strategy Tester |
| **SQLite** | Stores jobs, results and the ranking |

## Why the language model does not run the backtest

A common beginner mistake is to ask ChatGPT or Claude to backtest a strategy. A language model does not replay the market tick by tick. It can return numbers that look plausible and are made up.

That is why the roles are separate here. The model may suggest ideas. The result always comes from MetaTrader 5, calculated on recorded price data.

## Tick data

MetaTrader 5 can replay every recorded price change ("every tick based on real ticks"). The Research Factory uses two sources:

- **Broker data:** the ticks MetaTrader 5 loads from the broker
- **Third-party data:** ticks from providers such as Dukascopy, imported as separate symbols

![Ranking: 30 runs with market, timeframe, number of trades and tick quality](images/ranking.jpg)

The ranking lists every run with its data quality. Result columns are covered here, because this project makes no statement about returns.

After each run, the program reads from the tester log how dense the tick data was. Runs on weak data are marked.

![Builder: strategy types, timeframes and walk-forward](images/builder.jpg)

## Code excerpts

| Excerpt | Problem it solves |
|---|---|
| [LLM validation](excerpts/01_llm_validation_retry.py) | The model returns invalid values |
| [Queue](excerpts/02_crash_safe_queue.py) | A crash costs hours, or tests run twice |
| [Memory guard](excerpts/03_memory_guard.py) | Overnight runs crash because memory is full |
| [MetaTrader 5 run](excerpts/04_metatrader_run.py) | The tester hangs or closes without a result |
| [Tick quality](excerpts/05_tick_quality.py) | Good results on poor data |
| [Walk-forward](excerpts/06_walk_forward.py) | Strategies only fit the past |

The excerpts are shortened and do not run on their own. The full source code is private. I am happy to walk you through it in a call.

## Status

Personal project, built by me from concept to troubleshooting of overnight runs. This is about the method and the technology. It makes no statement about returns and is not investment advice.

**Tech:** Python, MQL5, MetaTrader 5, SQLite, Pydantic, Ollama, Tkinter

**Contact:** Florin Capris, AI Automation Engineer, [florin@trendinary.de](mailto:florin@trendinary.de)

All rights reserved, see [LICENSE](LICENSE).
