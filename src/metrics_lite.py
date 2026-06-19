"""Lite metrics example for public portfolio use."""

from __future__ import annotations

from statistics import mean


SAMPLE_TRADES = [
    {"symbol": "AAA", "pnl_pct": 1.2, "reason": "target"},
    {"symbol": "BBB", "pnl_pct": -0.8, "reason": "stop"},
    {"symbol": "CCC", "pnl_pct": 0.4, "reason": "timeout"},
    {"symbol": "AAA", "pnl_pct": 1.8, "reason": "target"},
]


def summarize(trades: list[dict]) -> dict:
    pnl_values = [float(t["pnl_pct"]) for t in trades]
    wins = [p for p in pnl_values if p > 0]
    losses = [p for p in pnl_values if p <= 0]
    return {
        "count": len(trades),
        "win_rate": round(len(wins) / len(trades), 4) if trades else 0,
        "avg_pnl_pct": round(mean(pnl_values), 4) if pnl_values else 0,
        "gross_win_pct": round(sum(wins), 4),
        "gross_loss_pct": round(sum(losses), 4),
    }


if __name__ == "__main__":
    print(summarize(SAMPLE_TRADES))
