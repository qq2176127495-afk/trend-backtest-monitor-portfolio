# Trend Backtest Monitor Portfolio

短期趋势追踪回测与信号监控系统的脱敏作品集仓库。

> This repository is a public case-study version. It documents architecture and engineering practices without publishing private strategy logic or production trading code.

## Overview

This portfolio project demonstrates a modular Python workflow for:

- historical data loading
- event-driven backtesting
- multi-symbol timeline simulation
- signal module abstraction
- metrics calculation
- real-time signal monitoring
- parameter comparison

## Engineering Principles

- indicators should only use currently available bar data
- simulated fills should avoid look-ahead bias
- all symbols and all signals should be recorded
- metrics and strategy modules should be separable
- private strategy parameters should not be published

## Tech Stack

- Python
- JSON data files
- event-driven backtest engine design
- EMA / ADX style technical indicators
- CLI scripts
- Linux and Windows automation scripts

## Public Scope

Included:

- high-level architecture
- portfolio platform copy
- synthetic metrics sample
- screenshot guide

Not included:

- complete signal source code
- private entry/exit rules
- exchange credentials
- production logs
- VPS deployment details

## Repository Structure

```text
.
├── README.md
├── docs/
│   ├── architecture.md
│   ├── programinn-copy.md
│   └── screenshot-guide.md
└── examples/
    └── sample_backtest_summary.md
```

## License

MIT License for documentation and synthetic examples only.
