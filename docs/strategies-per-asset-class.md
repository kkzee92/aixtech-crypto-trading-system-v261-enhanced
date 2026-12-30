# Strategies per Asset Class (v261)

Enhanced with Hull Moving Average (HMA) and Volume Oscillator proxies for better lag-reduced trend and volume momentum confirmation across classes.

- **BTC**: Conservative multi-horizon with high weight on ADX, Ichimoku, Stochastic, Keltner, Donchian, HMA.
- **ETH**: Funding rate + ETH/BTC relative + OFI + Donchian + HMA.
- **Alts**: Liquidity ranked momentum with OFI/CVD/Keltner/Donchian/Volume Osc.
- **DeFi**: On-chain TVL proxy + narrative + PSAR/HMA trailing awareness.

See source modules in `src/strategies/` for implementation details.
