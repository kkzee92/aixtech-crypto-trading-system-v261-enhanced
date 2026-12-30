# aixtech-crypto-trading-system-v261-enhanced

**v261 Enhanced Paper-Only Cryptocurrency Trading Information System**

Multi-factor adaptive strategies tailored per asset class (BTC, ETH, Major Alts, Mid/Small Caps, Stables, DeFi), refined technical indicators with multi-horizon alignment, **regime-adaptive dynamic weights**, adaptive confluence scoring (StochRSI, Supertrend proxy, VWAP, MACD histogram, Bollinger Band deviation, ADX, OBV, Ichimoku, CCI, Williams %R, MFI, Force Index, CMF, Aroon, RSI divergence, volume profile, SMI, TSI, CVD, Stochastic Oscillator (K/D), Order Flow Imbalance (OFI) proxy, Keltner Channel position proxy, Donchian Channel breakout proxy, Parabolic SAR proxy, **Hull Moving Average (HMA) proxy, Volume Oscillator proxy**), advanced anomaly detection, and strengthened zero-trust cyber/data security architecture incorporating AI-agent harness patterns, expanded context redaction, structured output validation, and immutable audit chaining from zeekiankok92 and prior versions.

> **Educational / Research / Paper-Trading Framework Only**  
> This is **not** a production trading bot. Never use real API keys with withdrawal or transfer permissions. Prefer fully isolated paper trading, testnets, or simulated environments. The authors accept no liability for any losses.

## Key Enhancements in v261

- **Adaptive multi-factor strategies**: Regime-aware dynamic weighted confluence scoring (trending vs ranging vs volatile adjustments), volatility-adjusted thresholds and size scaling, refined multi-horizon (EMA + Supertrend + ADX + Ichimoku + CCI + Williams%R + MFI + CMF + Aroon + RSI-div + SMI + TSI + Stochastic + OFI + Keltner + Donchian + PSAR + **HMA + Volume Osc** proxies), momentum and volume filters.
- **New indicators/proxies**: Hull Moving Average (HMA) direction/position proxy for reduced lag trend confirmation; Volume Oscillator proxy for volume momentum confirmation; enhanced integration with Donchian/PSAR/Keltner/OFI.
- **Improved asset-class specialization**: Distinct adaptive parameters and weight profiles for BTC (conservative, high ADX/Ichimoku/Stochastic/Keltner/Donchian/HMA preference), ETH (funding + relative + OFI + Donchian + HMA), Alts (liquidity-ranked + OFI/CVD/Keltner/Donchian/Volume Osc), DeFi (higher controls + on-chain + OFI + PSAR + HMA).
- **Advanced anomaly & regime detection**: Pre-filters with dynamic thresholds; ADX + Stochastic + OFI + CVD + Keltner + Donchian + HMA-based trend strength; regime-aware size scaling and weight adjustment.
- **Strengthened zero-trust & data security**: Expanded redacted agent contexts (additional patterns for AWS keys, Discord/Telegram tokens, more wallet formats, exchange signatures, API nonces, private keys, HSM/TEE references); no raw keys; deterministic risk gates with tighter Stochastic/OFI/CVD/Keltner/Donchian/HMA checks; HMAC-chained immutable audit logs with correlation IDs and expanded metadata; multi-layer kill switches; input validation; AI-agent harness isolation patterns from zeekiankok92; structured signal validation; rate-limit and circuit-breaker stubs.
- **New utilities**: Enhanced context redactor (AWS + expanded patterns + more crypto formats + HSM), stronger audit chaining, HMA/Volume Osc/Donchian/PSAR/Keltner/OFI integration stubs, improved signal schema validation.
- **Builds on**: v260, prior aixtech series, and patterns from https://github.com/zeekiankok92.

## Architecture Overview

```
Data Ingestion (WebSocket + REST fallback + anomaly pre-filter + multi-source + CVD + OFI + Keltner + Donchian + HMA + Volume Osc)
        ↓
Multi-Agent Analysis Layer (specialists — fully redacted snapshots only)
        ↓
Multi-Factor Strategy Modules (per asset class + adaptive indicators + regime-adaptive weighted confluence)
        ↓
Deterministic Risk Gate (hard-coded rules + anomaly + volatility + ADX + Stochastic + OFI + CVD + Keltner + Donchian + HMA + liquidity + ...)
        ↓
Paper / Simulated Execution Engine
        ↓
Immutable Audit Log + State Store + Monitoring / Kill Switch
```

See `docs/` for detailed architecture, security, and strategy documentation.

## Asset-Class Strategies (Enhanced v261)

| Asset Class          | Primary Style                          | Key Indicators                              | Risk Profile |
|----------------------|----------------------------------------|---------------------------------------------|--------------|
| BTC                  | Adaptive multi-horizon trend + regime + Stochastic/OFI/Keltner/Donchian/HMA | EMA, StochRSI, MACD, ATR, VWAP, BB, Supertrend, ADX, OBV, Ichimoku, CCI, Williams%R, MFI, CMF, Aroon, RSI div, Vol profile, SMI, TSI, CVD, Stochastic K/D, OFI, Keltner, Donchian, PSAR, HMA, Vol Osc | Lower        |
| ETH                  | Trend + funding + relative strength    | EMA, RSI/StochRSI, MACD, Funding, ETH/BTC, ADX, Stochastic, OFI, CVD, TSI, Keltner, Donchian, HMA | Medium       |
| Major Alts           | Momentum + relative strength ranking   | RSI, Volume/OBV, Correlation to BTC, ATR, BB, ADX, CMF, Vol profile, SMI, TSI, CVD, OFI, Stochastic, Keltner, Donchian, Vol Osc | Medium       |
| Mid/Small Caps       | High-vol breakout with liquidity filter| ATR, Volume surge, Spread, Supertrend, ADX, OFI, CVD, Stochastic, Keltner, Donchian, HMA | Higher       |
| Stablecoins          | Peg deviation + yield monitoring       | Price deviation, Funding                   | Lowest       |
| DeFi tokens          | Technical + on-chain / narrative       | TVL proxy, Volume/OBV, Regime, Supertrend, CMF, RSI div, SMI, TSI, OFI, Keltner, PSAR, HMA | Higher       |

## Quick Start (Paper Mode)

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp config/example.env .env
# Edit .env carefully — never commit secrets

python -m src.main --mode paper --strategy btc_trend
```

## Security Checklist (Zero-Trust Focus)

- [ ] API keys only in env / secrets manager; trade-only scope (no withdraw)
- [ ] Agents never receive raw credentials; use redaction utilities
- [ ] IP allowlisting + TLS 1.3 + certificate pinning where possible
- [ ] Pre-trade risk gates + anomaly thresholds active
- [ ] Kill switches tested at strategy, account, and platform levels
- [ ] Immutable audit logs with HMAC chaining or signed entries
- [ ] Regular key rotation and secret scanning in CI
- [ ] Dependency pinning + vulnerability scanning
- [ ] Agent isolation, redacted context, input validation, structured output (AI harness patterns from zeekiankok92)
- [ ] Encryption at rest for state; least-privilege access controls
- [ ] ADX/Stochastic/OFI/CVD/Keltner/Donchian/HMA/regime filters to avoid low-strength entries
- [ ] Rate-limit and circuit-breaker stubs on data feeds
- [ ] Order-flow, CVD, Keltner, Donchian, HMA, and Volume Osc divergence monitoring for volume anomalies

## Disclaimer

Cryptocurrency trading involves substantial risk of loss. This software is provided solely for educational and research purposes. No guarantees of profitability or safety are made.

## License

MIT License — see [LICENSE](LICENSE).
