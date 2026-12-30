"""ETH trend strategy with funding, relative strength, Donchian, and HMA (v261)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class ETHTrendStrategy(BaseStrategy):
    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        relative = market_snapshot.get("eth_btc_relative", 1.0)
        funding = market_snapshot.get("funding_rate", 0)
        ofi = market_snapshot.get("ofi", 0)
        donchian = market_snapshot.get("donchian_breakout", 0.5)
        keltner = market_snapshot.get("keltner_position", 0.5)
        hma_bull = market_snapshot.get("hma_bullish", False)
        adx = market_snapshot.get("adx", 20)
        regime = market_snapshot.get("regime", "unknown")

        action = "hold"
        confidence = 0.0
        size_hint = 0.0
        rationale = "ETH: insufficient confluence with relative/funding/Donchian/HMA."

        if relative > 1.01 and funding < 0.0005 and ofi > 0.05 and donchian > 0.45 and keltner < 0.7 and hma_bull and adx > 22:
            action = "buy"
            confidence = 0.64 if regime == "trending" else 0.50
            size_hint = 0.022 if regime == "trending" else 0.012
            rationale = "ETH outperforming BTC with positive OFI, moderate funding, Donchian/Keltner/HMA support."
        elif relative < 0.99 or funding > 0.001 or ofi < -0.08 or donchian < 0.3 or not hma_bull:
            action = "sell"
            confidence = 0.68
            size_hint = 0.015
            rationale = "ETH underperforming or high funding / negative flow / weak Donchian/HMA."

        return {
            "action": action,
            "confidence": round(confidence, 3),
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {"relative": relative, "funding": funding, "ofi": ofi, "donchian": donchian, "hma_bullish": hma_bull, "version": "v261"},
        }
