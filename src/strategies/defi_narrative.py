"""DeFi narrative strategy with on-chain TVL, PSAR, and HMA (v261)."""

from typing import Any, Dict
from src.strategies.base import BaseStrategy


class DeFiNarrativeStrategy(BaseStrategy):
    def generate_signal(self, market_snapshot: Dict[str, Any]) -> Dict[str, Any]:
        tvl_change = market_snapshot.get("tvl_change", 0)
        ofi = market_snapshot.get("ofi", 0)
        psar_bull = market_snapshot.get("psar_bullish", False)
        hma_bull = market_snapshot.get("hma_bullish", False)
        volume_ratio = market_snapshot.get("volume_ratio", 1.0)
        regime = market_snapshot.get("regime", "unknown")

        action = "hold"
        confidence = 0.0
        size_hint = 0.0
        rationale = "DeFi: insufficient on-chain or technical confirmation."

        if tvl_change > 0.02 and ofi > 0.06 and psar_bull and hma_bull and volume_ratio > 1.1:
            action = "buy"
            confidence = 0.55 if regime == "trending" else 0.38
            size_hint = 0.015 if regime == "trending" else 0.006
            rationale = "Positive TVL change with OFI, PSAR/HMA bullish, and volume support."
        elif tvl_change < -0.03 or ofi < -0.12 or not psar_bull or not hma_bull:
            action = "sell"
            confidence = 0.70
            size_hint = 0.010
            rationale = "Negative TVL or weak technical (PSAR/HMA) confirmation."

        return {
            "action": action,
            "confidence": round(confidence, 3),
            "size_hint": size_hint,
            "rationale": rationale,
            "metadata": {"tvl_change": tvl_change, "ofi": ofi, "psar": psar_bull, "hma": hma_bull, "version": "v261"},
        }
