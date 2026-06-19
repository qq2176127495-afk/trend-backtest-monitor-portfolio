# Architecture

## Backtest Flow

```text
Historical bars
  -> symbol loader
  -> global timeline
  -> signal module
  -> simulated broker
  -> position lifecycle
  -> closed trades
  -> metrics summary
```

## Signal Monitor Flow

```text
Public market API
  -> symbol scanner
  -> bar fetcher
  -> indicator calculation
  -> score filtering
  -> JSON/console output
```

## Portfolio Safety

This repository intentionally describes the system shape rather than publishing the complete private strategy.
