# Architecture Overview (v261)

Modular paper-only information system:

1. **Data Ingestion Layer**: Simulated or paper feeds with anomaly pre-filtering, multi-source aggregation (CVD, OFI, Keltner, Donchian, HMA, Volume Osc proxies).
2. **Multi-Agent Analysis**: Isolated agents receiving only redacted snapshots (AI harness from zeekiankok92).
3. **Strategy Modules**: Per-asset-class adaptive multi-factor confluence with regime weights.
4. **Risk Gate**: Deterministic non-bypassable checks.
5. **Paper Execution**: Simulated fills only.
6. **Audit & Monitoring**: Immutable chained logs, kill switches.

All components emphasize zero-trust and educational use.
