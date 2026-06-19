# Backtest Metrics Lite

Python 简化回测统计 Lite 版。

> 这是公开展示用的阉割版示例，只展示“读取样例数据、计算基础统计、输出摘要”的工程方式。它不包含完整策略源码、私有信号规则、真实资金数据或可直接实盘使用的逻辑。

## Lite 版包含

- `src/metrics_lite.py`：读取合成交易样例并计算基础统计
- `examples/sample_backtest_summary.md`：脱敏统计结果示例
- `docs/architecture.md`：简化流程说明

## Lite 版不包含

- 私有入场/出场规则
- 完整回测引擎
- 策略参数和调参结果
- 交易所账号、订单、仓位
- 生产日志和服务器部署配置

## 使用方式

```bash
python src/metrics_lite.py
```

## 适用场景

- 展示 Python 数据统计能力
- 展示 CSV/JSON 数据读取和摘要计算
- 作为客户项目的基础模板

如果需要完整回测、数据采集、图表、数据库、定时任务或 Web 页面，需要按实际业务另行开发。
